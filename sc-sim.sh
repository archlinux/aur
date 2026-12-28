#!/bin/bash
# Gra i piekarnia szukaja danych obok swojego pliku i tam zapisuja mapy, a /opt jest tylko do odczytu.
# Dlatego kazdy gracz ma folder gry: programy skopiowane, dane dowiazane, a cache, nmt, colors i heights wlasne.
set -euo pipefail
S=/opt/sc-sim
L="${XDG_DATA_HOME:-$HOME/.local/share}"
D="${SC_SIM_DIR:-${DARKO_AUTKO_DIR:-$L/sc-sim}}"
# Dawna nazwa gry: folder gracza (mapy, cache, wlasne dane) przechodzi w calosci; gdy sie nie da, gra zostaje przy starym.
if [ "$D" = "$L/sc-sim" ] && [ ! -e "$D" ] && [ -d "$L/darko-autko" ]; then
  if mv "$L/darko-autko" "$D"; then rm -f "$D/VERSION.txt"; else D="$L/darko-autko"; fi # bez VERSION.txt dowiazania powstana od nowa
fi
mkdir -p "$D/cache" "$D/nmt" "$D/colors" "$D/heights"
if ! cmp -s "$S/VERSION.txt" "$D/VERSION.txt" || [ ! -x "$D/simulator" ] || [ ! -x "$D/baker" ]; then
  for f in simulator baker; do cp --reflink=auto "$S/$f" "$D/$f.new"; chmod 755 "$D/$f.new"; mv -f "$D/$f.new" "$D/$f"; done
  for p in "$S"/*; do n="${p##*/}"
    case "$n" in simulator|baker|heights|VERSION.txt) continue ;; esac
    # wlasny folder gracza (np. zmienione buildings) zostaje
    if [ -L "$D/$n" ] || [ ! -e "$D/$n" ]; then ln -sfn "$p" "$D/$n"; fi
  done
  cp -rn --no-preserve=mode "$S/heights/." "$D/heights/" || true # wlasne pomiary zostaja
  cp --no-preserve=mode "$S/VERSION.txt" "$D/VERSION.txt"
fi
cd "$D"
exec ./simulator "$@"
