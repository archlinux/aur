#!/bin/bash
set -e

src=/usr/share/lorex-cloud-client
export WINEPREFIX="${XDG_DATA_HOME:-$HOME/.local/share}/lorex-cloud-client"
export WINEDLLOVERRIDES="${WINEDLLOVERRIDES:-mscoree,mshtml,winemenubuilder.exe=}"
app="$WINEPREFIX/drive_c/LorexCloud"
data="$WINEPREFIX/drive_c/users/Public/LorexCloud"

# The app quits unless it can create files beside its exe and finds its default config in $data.
mkdir -p "$app" "$data"
ln -sfn -t "$app" "$src"/*
find "$app" -xtype l -delete
cp --update=none -t "$data" "$src"/*.{dat,ini,xml} "$src/xls_head.txt"

cd "$app"
exec wine 'C:\LorexCloud\lorex-start.exe'
