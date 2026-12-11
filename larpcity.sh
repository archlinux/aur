#!/usr/bin/env bash
# larpcity — launcher for the LarpCity Linux/Proton build installed under /opt/larpcity.
#
# The game's own files are NOT part of this package. Point LarpCity at your
# Xbox Series copy in ~/.config/larp/linux.env:
#
#   LARP_GAME_EXE="/path/to/Grand Theft Auto VI/game_scarlett_master.exe"
#
# Optional overrides:
#   LARPCITY_CONSOLE=series-x   console profile (default: series-s)
#   MANGOHUD=1                  draw the MangoHud overlay
#   LARPCITY_LIBDIR=/opt/larpcity
set -uo pipefail

LIBDIR="${LARPCITY_LIBDIR:-/opt/larpcity}"
LAUNCHER="$LIBDIR/linux/run.sh"

if [[ ! -x $LAUNCHER ]]; then
  printf 'larpcity: %s not found; is the package installed correctly?\n' "$LAUNCHER" >&2
  exit 1
fi

# A graphical session is required: umu-run needs the session's display and
# otherwise hangs on C:\windows\system32\steam.exe without printing anything.
if [[ -z ${DISPLAY:-} && -z ${WAYLAND_DISPLAY:-} ]]; then
  printf 'larpcity: no DISPLAY or WAYLAND_DISPLAY in this shell; start it from your desktop session.\n' >&2
  exit 1
fi

args=("$@")
console_given=0
for a in "${args[@]}"; do
  [[ $a == --console* ]] && console_given=1
done
if (( ! console_given )); then
  args+=(--console "${LARPCITY_CONSOLE:-series-s}")
fi

cd "$LIBDIR" || exit 1
exec ./linux/run.sh --no-tail -- "${args[@]}"
