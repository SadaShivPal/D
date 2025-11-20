
---
## Docker & Migrations (added)
A `docker-compose.yml` and helper scripts were added to run Postgres and apply Alembic migrations automatically.

Run migrations locally with:
```
pip install -r requirements.txt
alembic -c alembic.ini upgrade head
```

Or using Docker Compose:
```
docker-compose up --build
```

## APK / Android Bundle build
I cannot build an APK or Android bundle in this environment because it requires the Android SDK and native toolchain. Instead, I added a `Makefile` target `build-apk` and `docker/Dockerfile.backend` as placeholders.
To build an Android artifact, run these steps locally or on CI with Android SDK installed:
- Install Node.js, Yarn/NPM, React Native CLI, Android SDK, and Xcode (for iOS)
- From the app directory (where package.json exists) run `npx react-native run-android --variant=release` or follow your Gradle build steps.
You can also create a CI workflow (GitHub Actions) to run the build in a macOS/Linux runner with the SDK installed; tell me if you want that workflow file generated.
