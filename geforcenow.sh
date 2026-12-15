#!/bin/bash

app=/opt/geforcenow
state=${XDG_STATE_HOME:-$HOME/.local/state}/NVIDIA/GeForceNOW

# The client quits silently if its state directory can't be created, and outside
# Flatpak it only looks for its own files in ~/.var/NVIDIA/GeForceNOW.
mkdir -p "$state" "$HOME/.var/NVIDIA"
ln -sfnT "$app" "$HOME/.var/NVIDIA/GeForceNOW"

# Holds only libBifrost2.so, so programs opened from the client are unaffected.
export LD_LIBRARY_PATH="$app/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
unset LD_PRELOAD

cd "$app/cef" || exit

while true; do
  ./GeForceNOW "$@"
  status=$?
  [[ -e $state/restart.json ]] || exit "$status"
  rm -f "$state/restart.json"
done
