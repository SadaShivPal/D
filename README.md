

# Integrated WebSocket & Leaderboard

This merged repo integrates your uploaded backend with:
- ws_server.py : a websocket endpoint `/ws/{user_id}` that pushes P&L updates (demo)
- leaderboard_worker.py : a script to compute today's leaderboard and populate Redis sorted set

How to run:
1. Ensure you have Python and dependencies installed (fastapi, uvicorn, asyncpg, aioredis)
2. From the backend root (where ws_server.py and leaderboard_worker.py live) run:
   uvicorn ws_server:app --reload --port 8000
3. Run leaderboard worker:
   python leaderboard_worker.py

Android:
- The android/ folder contains a sample app that connects to ws://10.0.2.2:8000/ws/123 on emulator.

Security note:
- The demo websocket accepts connections without validating tokens. In production, validate the access token on handshake.


## Running locally with Docker Compose (Redis + Backend)

A lightweight docker-compose file is included for local development.

1. Copy `.env` and set JWT_SECRET:
   ```
   cp .env .env.local
   # edit .env.local to set JWT_SECRET
   ```
2. Start via docker-compose:
   ```
   docker-compose -f docker-compose.local.yml up --build
   ```
3. The backend will be available at `http://localhost:8000` and WebSocket at `ws://localhost:8000/ws/{user_id}?token={jwt}`.

4. To test with the Android emulator, open the Android project in Android Studio and run on emulator.
   Use `10.0.2.2` as host (emulator -> host machine). Save a JWT in the app and connect.

