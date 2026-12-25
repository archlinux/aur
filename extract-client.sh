#!/bin/bash
# Lay out the WeCom client from Tencent's installer without running it.
# Usage: extract-client.sh INSTALLER OUTDIR. Creates OUTDIR/app (the program directory), OUTDIR/mailbak (the resources
# that WeMail expects in the user's AppData) and OUTDIR/dlls (Microsoft's runtimes for the Windows system directories).
set -euo pipefail

here=$(dirname "$(realpath "$0")")
installer=$1 out=$(realpath -m "$2")
raw=$out/raw app=$out/app
mkdir -p "$app"
7z x -y -bso0 -bsp0 -o"$raw" "$installer"
mv "$raw"/[0-9]*.* "$raw"/{WXWork,Uninstall}.exe "$raw/\$PROGRAMFILES/WXWork/WXWorkUpgrader" "$app/"
mv "$raw/\$APPDATA/Tencent/WeMail/WeMailBak/Base" "$out/mailbak"
rm -r "$raw"

cd "$app"/[0-9]*.*
unpack() { # DIRECTORY ARCHIVE
  mkdir -p "$1"
  bsdtar -xf "$2" -C "$1"
  rm "$2"
}
unpack WeMeet wemeet.zip
unpack FlutterPlugins FlutterPlugins.zip
unpack hotword dict.zip
unpack WeComAgent wecomagent-runtime-python-windows-*.zip
ln WeComAgent/wecom-agent.exe WeComAgent/wecom.exe
python3 "$here/patch-client.py" .

# Wine's own versions of these lack functions that WeMail and the meetings need, and not every program has them in its
# own directory. The client brings both a 32-bit and a 64-bit set.
mkdir -p "$out/dlls/x86" "$out/dlls/x64"
runtimes=({concrt,vccorlib}140.dll msvcp140{,_1,_2,_atomic_wait,_codecvt_ids}.dll vcruntime140{,_threads}.dll ucrtbase.dll)
ln "${runtimes[@]}" vcomp140.dll compatible_web/d3dcompiler_47.dll "$out/dlls/x86/"
(cd WXWorkTPPlayer && ln "${runtimes[@]}" vcruntime140_1.dll "$out/dlls/x64/")

chmod -R u=rwX,go=rX "$app" "$out/mailbak" "$out/dlls"
