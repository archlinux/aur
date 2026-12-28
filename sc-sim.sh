#!/bin/bash
set -euo pipefail
S=/opt/sc-sim
L="${XDG_DATA_HOME:-$HOME/.local/share}"
D="${SC_SIM_DIR:-${DARKO_AUTKO_DIR:-$L/sc-sim}}"
mkdir -p "$D/cache" "$D/nmt" "$D/colors" "$D/heights"
if ! cmp -s "$S/VERSION.txt" "$D/VERSION.txt" || [ ! -x "$D/SC-Sim" ] || [ ! -x "$D/baker" ]; then
  for f in SC-Sim baker; do cp --reflink=auto "$S/$f" "$D/$f.new"; chmod 755 "$D/$f.new"; mv -f "$D/$f.new" "$D/$f"; done
  for p in "$S"/*; do n="${p##*/}"
    case "$n" in SC-Sim|baker|heights|VERSION.txt) continue ;; esac
    if [ -L "$D/$n" ] || [ ! -e "$D/$n" ]; then ln -sfn "$p" "$D/$n"; fi
  done
  cp -rn --no-preserve=mode "$S/heights/." "$D/heights/" || true
  rm -f "$D/simulator" "$D/simulator.pck"
  cp --no-preserve=mode "$S/VERSION.txt" "$D/VERSION.txt"
fi
cd "$D"
exec ./SC-Sim "$@"
