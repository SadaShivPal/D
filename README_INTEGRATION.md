# Unified Architecture & Integration Guide

This repository has been adapted to support a single cross-platform client (React Native / Expo + react-native-web) that can serve Android, iOS and Web, and a backend providing REST + WebSocket endpoints.

## Architecture summary
- **Backend** (FastAPI): provides REST under `/api/v1/...` and WebSocket at `/ws`. Requires `JWT_SECRET` in production.
- **Cross-platform client** (`/crossplatform_app`): Expo React Native app that runs on Android, iOS, and web. Uses `REACT_APP_API_URL` (web) or `EXPO_PUBLIC_API_URL` (mobile) to locate backend.
- **Android native**: legacy native Android project is kept under `android/` if you need native features, but recommended primary development is in `crossplatform_app` for shared code.

## Run locally (dev)
1. Copy `.env.example` to `.env` and set values. For dev you can use:
   ```env
   JWT_SECRET=devsecret
   REACT_APP_API_URL=http://localhost:8000
   EXPO_PUBLIC_API_URL=http://10.0.2.2:8000
   CORS_ORIGINS=http://localhost:19006,http://localhost:19000,http://localhost:8000
   ```
2. Start services:
   ```bash
   docker-compose up --build
   ```
   Backend will be available at `http://localhost:8000`.
3. Run cross-platform app:
   ```bash
   cd crossplatform_app
   npm install
   npm start
   ```
   - For Android emulator use **10.0.2.2** host to reach the machine running Docker.
   - For iOS simulator use `localhost`.
   - For web, Expo will open in browser and use `REACT_APP_API_URL`.

## Notes on auth and websockets
- WebSocket connects to `ws://<host>/ws?token=<JWT>` or you can pass `Authorization: Bearer <JWT>` during the initial handshake. The backend accepts both forms.
- Ensure CORS_ORIGINS includes the domains used by web/local dev.

## Next improvements (optional)
- Move native-only features to the `android/` module and expose bridging APIs to the cross-platform app if needed.
- CI: add unit tests and e2e tests for the cross-platform client using Detox or Cypress (for web).
