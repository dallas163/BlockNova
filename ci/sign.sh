#!/usr/bin/env bash
# Run only after verifying the unsigned release inputs.
set -euo pipefail
umask 077
sdk="${ANDROID_HOME:?}/build-tools/36.0.0"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
: "${NOVA_KEYSTORE:?missing encrypted PKCS12}"
: "${NOVA_PASSWORD:?missing keystore password}"
printf '%s' "$NOVA_KEYSTORE" | tr -d '[:space:]' | base64 --decode > "$tmp/nova.p12"
unset NOVA_KEYSTORE
cert=$(keytool -exportcert -storetype PKCS12 -keystore "$tmp/nova.p12" -alias nova -storepass:env NOVA_PASSWORD | sha256sum | cut -d' ' -f1)
expected=$(cat ci/release-cert.sha256)
if [[ "$cert" != "$expected" ]]; then
  echo "Unexpected signing certificate. Release cancelled." >&2
  exit 1
fi
"$sdk/apksigner" sign --ks "$tmp/nova.p12" --ks-key-alias nova --ks-pass env:NOVA_PASSWORD --key-pass env:NOVA_PASSWORD --out "$tmp/game.apk" "$1"
jarsigner -keystore "$tmp/nova.p12" -storetype PKCS12 -storepass:env NOVA_PASSWORD \
  -keypass:env NOVA_PASSWORD -signedjar "$tmp/game.aab" "$3" nova
unset NOVA_PASSWORD
jarsigner -J-Duser.language=en -verify "$tmp/game.aab" > "$tmp/bundle-verification"
grep -F 'jar verified.' "$tmp/bundle-verification"
keytool -printcert -jarfile "$tmp/game.aab" -rfc > "$tmp/cert.pem"
test "$(openssl x509 -in "$tmp/cert.pem" -outform DER | sha256sum | cut -d' ' -f1)" = "$expected"
unzip -p "$tmp/game.aab" base/assets/index.html | cmp - app/src/main/assets/index.html
mv "$tmp/game.aab" "$4"
sha256sum "$4"
"$sdk/apksigner" verify --verbose --print-certs "$tmp/game.apk" | tee "$tmp/signature"
grep -Fx "Signer #1 certificate SHA-256 digest: $expected" "$tmp/signature"
"$sdk/zipalign" -c 4 "$tmp/game.apk"
"$sdk/aapt" dump badging "$tmp/game.apk" > "$tmp/info"
grep "^package: name='com.pershin.blocknova.stable'" "$tmp/info"
grep -Fx "application-label:'Block from Chapaevsk'" "$tmp/info"
grep "^launchable-activity: name='com.pershin.blocknova.MainActivity'" "$tmp/info"
if grep -q application-debuggable "$tmp/info"; then exit 1; fi
unzip -p "$tmp/game.apk" assets/index.html | cmp - app/src/main/assets/index.html
mv "$tmp/game.apk" "$2"
sha256sum "$2"
