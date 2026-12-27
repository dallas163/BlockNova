# Block Nova

Android game. Open the project in Android Studio or use the Block Nova Android workflow on main.

## Release signing

Keep the application ID com.pershin.blocknova.stable, the release certificate and the workflow file path unchanged across updates. GitHub builds increment versionCode using the workflow run number. Increase versionName in app/build.gradle and in the in-game settings for each new version.

The Actions repository secrets NOVA_KEYSTORE (base64 of the encrypted PKCS12) and NOVA_PASSWORD (its password) enable signing. The alias is nova. Keep both private and maintain an offline backup. Never commit either value. Only the public certificate fingerprint belongs in ci/release-cert.sha256.

If either secret is absent, Actions only exports a temporary unsigned artifact for offline signing. Do not install or distribute it. To sign locally with Android SDK Build Tools 36.0.0, set ANDROID_HOME and provide both secrets through the environment, then run bash ci/sign.sh unsigned.apk BlockNova.apk from the matching checkout. The script validates the certificate, package ID, entry point, alignment and game asset before producing the APK.

## Local development

The game runs offline in a WebView. The main game asset is app/src/main/assets/index.html. Open this folder in Android Studio with SDK Platform 36 and Build Tools 36.0.0. Build the debug package using assembleDebug. The development APK in app/build/outputs/apk/debug/ has a separate package name and does not update the signed game.

## Earlier release notes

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
