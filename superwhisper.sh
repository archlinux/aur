#!/bin/sh
# pacman updates this package, so the app's own updater stays off.
export SUPERWHISPER_UPDATE_DISABLED=1
exec /opt/superwhisper/run.sh "$@"
