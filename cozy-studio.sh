#!/bin/bash
# Launch the packaged Cozy Studio in installed (non-portable) mode.
#
# The server keeps .env.local, logs and extensions relative to its working
# directory, which upstream pins to the app root. /opt is read-only, so each
# user gets a working directory that links to the packaged app and holds a
# copy of the entry script. Library data goes to $XDG_DATA_HOME/cozy-studio.
set -uo pipefail
app=/opt/cozy-studio
data="${XDG_DATA_HOME:-$HOME/.local/share}"
case "$data" in /*) ;; *) data="$HOME/.local/share" ;; esac
work="$data/cozy-studio/app"

mkdir -p "$work/scripts" || exit 1
# Refresh links on every launch so they follow package upgrades.
find "$work" "$work/scripts" -maxdepth 1 -type l -delete
for entry in "$app"/* "$app"/.[!.]*; do
  name=${entry##*/}
  [ -e "$entry" ] || continue
  case "$name" in scripts | .env.local | logs | .update-pending) continue ;; esac
  ln -s "$entry" "$work/$name"
done
for entry in "$app"/scripts/*; do
  ln -s "$entry" "$work/scripts/${entry##*/}"
done
rm -f "$work/scripts/portable-start.ts"
cp "$app/scripts/portable-start.ts" "$work/scripts/portable-start.ts" || exit 1

unset STUDIO_PORTABLE
export STUDIO_MANAGED_RESTART=1
export PATH="$app/runtime:$PATH"
while true; do
  "$app/runtime/bun" run "$work/scripts/portable-start.ts" "$@"
  status=$?
  # 75 asks for a restart, for example after a settings change.
  if [ "$status" -eq 75 ]; then
    export STUDIO_PORTABLE_RESTART=1
    continue
  fi
  exit "$status"
done
