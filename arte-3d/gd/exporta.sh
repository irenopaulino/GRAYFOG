#!/bin/bash
# exporta.sh web|win|apk
D=/tmp/claude-0/s/831870821635/scratchpad/gd; cd $D/jogo; G=../bin/Godot_v4.5-stable_linux.x86_64; unset XDG_DATA_HOME
case $1 in
web) rm -rf ../saida/web; mkdir -p ../saida/web; timeout 60 $G --headless --path . --export-release Web ../saida/web/index.html > ../e1.log 2>&1; cd ../saida/web; for n in wasm pck; do perl -pi -e 's/<link[^>]*icon[^>]*>//g' index.html; gzip -9 -c index.$n > index-$n.bin; rm index.$n; done; rm -f index.png index.icon.png index.apple-touch-icon.png; ls -la;;
win) timeout 60 $G --headless --path . --export-release Windows ../saida/win/Grayfog.exe > ../e2.log 2>&1;;
apk) export GODOT_ANDROID_KEYSTORE_RELEASE_PATH=$D/debug.keystore GODOT_ANDROID_KEYSTORE_RELEASE_USER=androiddebugkey GODOT_ANDROID_KEYSTORE_RELEASE_PASSWORD=android; timeout 100 $G --headless --path . --export-release Android ../saida/Grayfog.apk > ../e3.log 2>&1; ls -la ../saida/*.apk; apksigner verify --print-certs ../saida/Grayfog.apk 2>&1 | grep -E "Signer|DOES NOT" | head -3;;
esac
