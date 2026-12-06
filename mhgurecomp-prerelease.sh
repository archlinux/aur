#!/bin/sh
# The pre-release beside the release (mhgurecomp-bin): its own program in /opt/mhgurecomp-prerelease, but the same
# player folder (game files, save, settings, mods, cheats, caches, log.txt), so don't run both at once.
export MHGU_HOME="${MHGU_HOME:-${XDG_DATA_HOME:-$HOME/.local/share}/MHGURecomp}"
# without these two the game looks beside its executable, read-only here
export MHGU_DATA_DIR="${MHGU_DATA_DIR:-$MHGU_HOME/data}"
export MHGU_BONUS_DIR="${MHGU_BONUS_DIR:-/opt/mhgurecomp-prerelease/bonus}"
# else the game writes its own menu entry at each start, running the executable directly: it hides this package's
# launcher and skips this script
export MHGU_NO_LAUNCHER=1
# the window's app id: the dock shows this package's entry for it, not the release's
export SDL_APP_ID=mhgurecomp-prerelease
exec /opt/mhgurecomp-prerelease/mhgurecomp "$@"
