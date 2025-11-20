# fifo_handler.py
from decimal import Decimal
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import models  # ensure your models.py includes Lot mapping or import models_lot

DATABASE_URL = 'postgresql://user:pass@localhost:5432/dumytrade'
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)

def process_fill_fifo(order_id, executed_qty, executed_price, fee=0):
    executed_qty = Decimal(executed_qty)
    executed_price = Decimal(executed_price)
    fee = Decimal(fee)

    session = Session()
    try:
        order = session.query(models.Order).filter(models.Order.id==order_id).with_for_update().one()
        participant_id = order.participant_id
        symbol = order.symbol
        side = order.side

        trade = models.Trade(order_id=order.id, participant_id=participant_id, symbol=symbol,
                             executed_quantity=executed_qty, executed_price=executed_price, side=side, fee=fee)
        session.add(trade)
        session.flush()

        order.executed_quantity = (order.executed_quantity or 0) + executed_qty
        order.executed_value = (order.executed_value or 0) + executed_qty * executed_price
        order.status = 'filled' if order.executed_quantity >= order.quantity else 'partially_filled'
        session.add(order)

        if side == 'buy':
            lot = models.Lot(participant_id=participant_id, symbol=symbol,
                             lot_quantity=executed_qty, remaining_quantity=executed_qty,
                             lot_price=executed_price, trade_id=trade.id)
            session.add(lot)

            pos = session.query(models.Position).filter_by(participant_id=participant_id, symbol=symbol).with_for_update().one_or_none()
            if not pos:
                pos = models.Position(participant_id=participant_id, symbol=symbol, quantity=executed_qty, avg_price=executed_price)
                session.add(pos)
            else:
                total_qty = pos.quantity + executed_qty
                if total_qty != 0:
                    new_avg = ((pos.avg_price * pos.quantity) + (executed_price * executed_qty)) / total_qty
                else:
                    new_avg = 0
                pos.avg_price = new_avg
                pos.quantity = total_qty
                session.add(pos)

            portfolio = session.query(models.Portfolio).filter_by(participant_id=participant_id).with_for_update().one()
            portfolio.cash = portfolio.cash - (executed_qty * executed_price) - fee
            session.add(portfolio)

        else:
            qty_to_sell = executed_qty
            realized_pnl = Decimal('0')
            lots = session.query(models.Lot).filter_by(participant_id=participant_id, symbol=symbol).filter(models.Lot.remaining_quantity > 0).order_by(models.Lot.bought_at.asc()).with_for_update().all()
            for lot in lots:
                if qty_to_sell <= 0:
                    break
                take = min(lot.remaining_quantity, qty_to_sell)
                realized = take * (executed_price - lot.lot_price)
                realized_pnl += realized
                lot.remaining_quantity = lot.remaining_quantity - take
                session.add(lot)
                qty_to_sell -= take

            if qty_to_sell > 0:
                raise Exception('Not enough lots to cover sell (shorting not supported)')

            pos = session.query(models.Position).filter_by(participant_id=participant_id, symbol=symbol).with_for_update().one_or_none()
            if not pos:
                pos = models.Position(participant_id=participant_id, symbol=symbol, quantity=-executed_qty, avg_price=0)
                session.add(pos)
            else:
                pos.quantity = pos.quantity - executed_qty
                if pos.quantity == 0:
                    pos.avg_price = 0
                session.add(pos)

            portfolio = session.query(models.Portfolio).filter_by(participant_id=participant_id).with_for_update().one()
            proceeds = executed_qty * executed_price - fee
            portfolio.cash = portfolio.cash + proceeds
            portfolio.realized_pl = (portfolio.realized_pl or 0) + realized_pnl
            session.add(portfolio)

        session.commit()
        return {'success': True, 'trade_id': trade.id}
    except Exception as e:
        session.rollback()
        raise
    finally:
        session.close()
