#!/bin/sh
# Launcher for The Ground Gives Way (by BtS, www.thegroundgivesway.com) under Wine.
#
# The game is a Windows console program. It runs in Wine's own console window
# (wineconsole), which gives its curses library the Windows console it expects;
# run straight in a Linux terminal it crashes.
#
# The game keeps its saves (slot0, slot1, ...) and settings (TGGW.ini) next to
# its program, and /opt is read-only, so each user gets their own folder in
# ~/.local/share/tggw/game whose files link to the installed game. The game's
# own Wine prefix lives in ~/.local/share/tggw/wine, apart from ~/.wine.

GAMEDIR=${TGGW_GAMEDIR:-/opt/tggw}
USERDIR=${XDG_DATA_HOME:-$HOME/.local/share}/tggw
PLAYDIR=$USERDIR/game
EXE="The Ground Gives Way.exe"

export WINEPREFIX="${TGGW_WINEPREFIX:-$USERDIR/wine}"
export WINEDEBUG="${WINEDEBUG:--all}"
# A console game needs neither Wine Mono nor Wine Gecko: don't offer to install them.
export WINEDLLOVERRIDES="mscoree=;mshtml=${WINEDLLOVERRIDES:+;$WINEDLLOVERRIDES}"

mkdir -p "$PLAYDIR" || exit 1
for f in "$GAMEDIR"/*; do
    t="$PLAYDIR/$(basename "$f")"
    # Refresh links (after an upgrade too), but never replace a real file.
    if [ -L "$t" ] || [ ! -e "$t" ]; then ln -sfn "$f" "$t"; fi
done

if [ ! -d "$WINEPREFIX/drive_c" ]; then
    echo "Setting up a Wine prefix for The Ground Gives Way (first run only)..." >&2
    wineboot -i >/dev/null 2>&1
fi

cd "$PLAYDIR" || exit 1
# wineconsole needs the full Windows path; it does not start in the current folder.
exec wineconsole "$(winepath -w "$PLAYDIR/$EXE")" "$@"
