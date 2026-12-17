# Final QA — Block from Chapaevsk 4.6

## Static checks performed
- ZIP archive integrity check.
- JavaScript syntax check with Node.js.
- Android manifest, Gradle configuration, app label, application ID, SDK levels and activity settings reviewed.
- Shape catalogue reviewed: 15 entries covering monomino, domino, straight and vertical trominoes, I/O/T/L/J/S/Z tetromino families and selected rotations.
- Level target formulas reviewed; campaign and adventure targets increase by level.
- Android system Back handling now routes to modal dismissal / pause before allowing app exit.
- Android version metadata bumped to versionCode 4 / versionName 4.6.

## Not verified in this environment
- Android Gradle compilation: Android SDK / Gradle are not installed in this environment.
- Real-device touch accuracy, vibration, audio playback, app lifecycle and display cutouts.
- Long-session memory/performance and low-end-device frame rate.
- Signed release APK / Android App Bundle. The included GitHub workflow builds a **debug APK only**.
- Google Play Console policy, data safety declaration, store listing, content rating, screenshots, signing and review.

## Release gate
Do not upload the debug APK to Google Play as the production release. Generate a signed Android App Bundle (AAB) with a protected upload key, test it on physical devices, and complete Play Console declarations first.
