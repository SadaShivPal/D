# models_lot.py - Lot model to complement existing models.py
from sqlalchemy import Column, Text, Numeric, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
import sqlalchemy as sa
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Lot(Base):
    __tablename__ = 'lots'
    id = Column(UUID(as_uuid=True), primary_key=True, server_default=sa.text('uuid_generate_v4()'))
    participant_id = Column(UUID(as_uuid=True), ForeignKey('participants.id', ondelete='CASCADE'), nullable=False)
    symbol = Column(Text, nullable=False)
    lot_quantity = Column(Numeric(20,8), nullable=False)
    remaining_quantity = Column(Numeric(20,8), nullable=False)
    lot_price = Column(Numeric(18,6), nullable=False)
    bought_at = Column(DateTime(timezone=True), server_default=sa.text('now()'))
    trade_id = Column(UUID(as_uuid=True), ForeignKey('trades.id'), nullable=True)
