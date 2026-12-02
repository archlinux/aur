#!/bin/sh
# G-Engine resolves Assets/, Data/ and GK3.ini relative to the working directory.
# Run from a per-user directory so the original game data can live in $HOME.
GENGINE_DIR="${XDG_DATA_HOME:-$HOME/.local/share}/gengine"

mkdir -p "$GENGINE_DIR/Data"
ln -sfn /opt/gengine/Assets "$GENGINE_DIR/Assets"
[ -e "$GENGINE_DIR/GK3.ini" ] || cp /opt/gengine/GK3.ini "$GENGINE_DIR/GK3.ini"

if [ -z "$(ls -A "$GENGINE_DIR/Data" 2>/dev/null)" ]; then
  echo "Copy the Gabriel Knight 3 data files (*.brn, *.bik, *.avi) into:" >&2
  echo "  $GENGINE_DIR/Data" >&2
fi

cd "$GENGINE_DIR" || exit 1
exec /opt/gengine/gk3 "$@"
