# Block from Chapaevsk — Android project
A portrait offline-first block puzzle prototype with an 8x8 board, three-piece tray, drag/drop preview, row/column clears, combo scoring, local best score, splash credit, sound toggle, RU/EN menu, haptic feedback, combo shake and particle bursts.

## Build APK
1. Open this folder in Android Studio (current stable).
2. Allow Gradle sync and install Android SDK Platform 35 if prompted.
3. Build > Build Bundle(s) / APK(s) > Build APK(s).
4. APK output: `app/build/outputs/apk/debug/app-debug.apk`.

The WebView game itself is in `app/src/main/assets/index.html`. The app uses no network permission; the optional font import falls back to system sans-serif offline.


## Version 4.0
See `UPDATE_4.0.txt` for the latest gameplay and build notes.
