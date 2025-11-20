#!/usr/bin/env bash
set -e
if [ -f .env ]; then export $(cat .env | xargs); fi
#!/usr/bin/env bash
echo "Starting FastAPI backend (uvicorn)..."
nohup uvicorn ws_server:app --port 8000 --reload > backend_uvicorn.log 2>&1 &
echo "Started ws_server on port 8000 (logs: backend_uvicorn.log)"
echo "To run leaderboard worker (once), execute:"
echo "  python leaderboard_worker.py"
