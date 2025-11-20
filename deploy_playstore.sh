#!/bin/bash
# deploy_playstore.sh - helper to build AAB and upload to Play Store via fastlane
# Requirements (on CI or dev machine):
#  - Java + Android SDK + Gradle
#  - fastlane (https://docs.fastlane.tools/)
#  - Service account JSON for Google Play API with 'Editor' role
#
# Usage: ./deploy_playstore.sh path/to/keystore.jks alias keystore_pass key_pass service_account.json track
set -e
echo "This script is a template. Configure fastlane and signingConfig in your Android project before use."
echo "1) Build AAB: ./gradlew bundleRelease"
echo "2) fastlane supply --api_key /path/to/service_account.json --package_name com.dumytrade --apk app/build/outputs/bundle/release/app-release.aab --track internal"
