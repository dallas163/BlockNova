# Block Nova

Android game. Open the project in Android Studio or use the Block Nova Android workflow on main.

## Release signing

Keep the application ID com.pershin.blocknova.stable, the release certificate and the workflow file path unchanged across updates. GitHub builds increment versionCode using the workflow run number. Increase versionName in app/build.gradle and in the in-game settings for each new version.

The Actions repository secrets NOVA_KEYSTORE (base64 of the encrypted PKCS12) and NOVA_PASSWORD (its password) enable signing. The alias is nova. Keep both private and maintain an offline backup. Never commit either value. Only the public certificate fingerprint belongs in ci/release-cert.sha256.

If either secret is absent, Actions only exports a temporary unsigned artifact for offline signing. Do not install or distribute it. To sign locally with Android SDK Build Tools 36.0.0, set ANDROID_HOME and provide both secrets through the environment, then run bash ci/sign.sh unsigned.apk BlockNova.apk from the matching checkout. The script validates the certificate, package ID, entry point, alignment and game asset before producing the APK.
