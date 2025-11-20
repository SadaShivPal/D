#!/usr/bin/env python3
\"\"\"Cross-platform launcher to run services for local testing.

Behavior:
- If Docker is available, runs `docker-compose up --build`.
- Otherwise, tries to start backend services directly (requires Python env with deps).

This is a best-effort script for local development and testing on Windows and macOS/Linux.
\"\"\"

import os, sys, subprocess, shutil, platform, pathlib

HERE = pathlib.Path(__file__).resolve().parent

def has_cmd(cmd):
    return shutil.which(cmd) is not None

def run_docker_compose():
    if not has_cmd("docker"):
        return False, "docker not installed"
    if not has_cmd("docker-compose") and not has_cmd("docker"):
        # docker compose may be subcommand
        pass
    cmd = ["docker-compose", "up", "--build"]
    try:
        subprocess.check_call(cmd, cwd=str(HERE))
        return True, None
    except FileNotFoundError:
        # try 'docker compose'
        try:
            subprocess.check_call(["docker", "compose", "up", "--build"], cwd=str(HERE))
            return True, None
        except Exception as e:
            return False, str(e)
    except Exception as e:
        return False, str(e)

def run_direct_backend():
    # start auth service in subprocess
    env = os.environ.copy()
    env.setdefault("DATABASE_URL", "sqlite:///./backend/dev_auth.db")
    env.setdefault("REDIS_URL", "")
    procs = []
    try:
        print("Starting backend services directly (no Docker). Make sure dependencies are installed.")
        auth = subprocess.Popen([sys.executable, "-m", "uvicorn", "backend.auth.main:app", "--host", "127.0.0.1", "--port", "8000"], env=env)
        procs.append(auth)
        dash = subprocess.Popen([sys.executable, "-m", "uvicorn", "backend.dashboard.main:app", "--host", "127.0.0.1", "--port", "8001"], env=env)
        procs.append(dash)
        print("Started auth (8000) and dashboard (8001). Press Ctrl+C to stop.")
        for p in procs:
            p.wait()
    except KeyboardInterrupt:
        print("Stopping processes...")
        for p in procs:
            p.terminate()
        return True, None
    except Exception as e:
        return False, str(e)

def main():
    ok, msg = run_docker_compose()
    if ok:
        return
    print("Docker-compose failed or not available:", msg)
    print("Falling back to direct python services (requires deps).")
    ok2, msg2 = run_direct_backend()
    if not ok2:
        print("Failed to start direct services:", msg2)
        sys.exit(1)

if __name__ == '__main__':
    main()
