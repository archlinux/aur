#!/bin/sh
# upstream only detects GE-Proton* folders, not the AUR proton-ge-custom-bin
_ge=/usr/share/steam/compatibilitytools.d/proton-ge-custom
if [ -z "${PROTONPATH:-}" ] && [ -x "$_ge/proton" ]; then
  export PROTONPATH="$_ge"
fi
cd /opt/vodka-continued || exit 1
exec ./vodka-continued-launcher "$@"
