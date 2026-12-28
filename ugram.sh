#!/usr/bin/sh
set -e

ELECTRON_BIN="${UGRAM_ELECTRON_BIN:-}"
if [ -z "$ELECTRON_BIN" ]; then
  if command -v electron >/dev/null 2>&1; then
    ELECTRON_BIN=electron
  elif command -v electron44 >/dev/null 2>&1; then
    ELECTRON_BIN=electron44
  elif command -v electron40 >/dev/null 2>&1; then
    ELECTRON_BIN=electron40
  else
    echo "ugram: no system electron binary found" >&2
    exit 1
  fi
fi

unset ELECTRON_RUN_AS_NODE
export ELECTRON_LOAD_DIST=1
exec "$ELECTRON_BIN" /usr/lib/ugram "$@"
