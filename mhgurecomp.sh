#!/bin/sh
# pacman owns /opt/mhgurecomp, so everything the game writes or the player adds lives in one folder of theirs:
# settings, mods, cheats, caches, log.txt, the game files (data/exefs, data/romfs) and the saves (save/, its default).
export MHGU_HOME="${MHGU_HOME:-${XDG_DATA_HOME:-$HOME/.local/share}/MHGURecomp}"
# without these two the game looks beside its executable, read-only here
export MHGU_DATA_DIR="${MHGU_DATA_DIR:-$MHGU_HOME/data}"
export MHGU_BONUS_DIR="${MHGU_BONUS_DIR:-/opt/mhgurecomp/bonus}"
# else the game writes ~/.local/share/applications/mhgurecomp.desktop at each start, running /opt/mhgurecomp/mhgurecomp
# directly: it hides this package's launcher and skips this script ("game files were not found")
export MHGU_NO_LAUNCHER=1
exec /opt/mhgurecomp/mhgurecomp "$@"
