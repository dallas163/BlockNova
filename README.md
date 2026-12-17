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

## Version 4.2 — polish pass
- Raised the drag preview above the finger and aligned the grabbed block to the board grid using the actual board cell pitch.
- Adventure symbols now travel with each piece, remain visible on placed cells, and grant symbol-specific score bonuses.
- Added drifting neon cubes to splash and main menu; increased the logo size and dimensional typography.
- Moved the creator credit to the bottom of the main menu and removed the Records menu entry.
- Layered sound effects with filtered synth tones; retained the existing music and haptics controls.

The JavaScript syntax was checked. Test touch feel, animation smoothness, and audio on the target Android device before publishing.


## Update 4.3

This update fixes drag-and-drop snapping to use the lifted visual piece anchor and the measured board-cell centers. It also refreshes the centered three-line logo, enlarges and centers main-menu controls, and reduces the frequency of C/U-shaped pieces. See `UPDATE_4.2.txt` for the detailed change log.

## Update 4.4
See `UPDATE_4.2.txt` for the 4.4 gameplay, scoring progression, ambient music, and neon typography changes.


## Update 4.5

Restores and improves the animated splash/menu atmosphere, and aligns the Classic mode Back button with the other modal actions.

## Version 4.6 — release audit corrections
- Updated Android version metadata to `versionCode 4` / `versionName 4.6`.
- Android system Back now dismisses the current modal, pauses an active game, and exits only from the main menu.
- See `FINAL_QA_4.6.md` for verified checks and remaining release gates.
