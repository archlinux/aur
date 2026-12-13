#!/bin/sh
# Launcher for The Ground Gives Way (by BtS, www.thegroundgivesway.com) under Wine.
#
# The game is a Windows console program. It runs in Wine's own console window
# (wineconsole), which gives its curses library the Windows console it expects;
# run straight in a Linux terminal it crashes unless the terminal is at least
# 91x37, and it never scales to fill the screen.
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

# Make the window as large as the screen allows. The game always uses 92x38
# characters, so pick the tallest console font for which 38 rows, the window's
# title bar and the panels still fit on the screen (Wine's console cannot go
# full screen: it only gains scrollbars and empty space). Set TGGW_FONT_HEIGHT
# to choose the character height in pixels yourself.
font_height=${TGGW_FONT_HEIGHT:-}
if [ -z "$font_height" ]; then
    # Usable screen area (screen minus panels) as "x, y, width, height".
    area=$(xprop -root _NET_WORKAREA 2>/dev/null | sed -n 's/.*= *//p')
    area_w=$(echo "$area" | cut -d, -f3 | tr -d ' ')
    area_h=$(echo "$area" | cut -d, -f4 | tr -d ' ')
    if [ -n "$area_w" ] && [ -n "$area_h" ]; then
        by_height=$(( (area_h - 50) / 38 ))  # 50 px for the title bar and borders
        by_width=$(( area_w * 10 / 552 ))    # 92 characters about 0.6 x height wide
        font_height=$(( by_height < by_width ? by_height : by_width ))
    fi
fi
case $font_height in ''|*[!0-9]*) font_height=16 ;; esac
[ "$font_height" -lt 16 ] && font_height=16
[ "$font_height" -gt 64 ] && font_height=64
# Only write the settings when they change: running reg takes a moment. The font
# is named too; without a name a new prefix gets squashed 8-pixel-wide characters.
if [ "$(cat "$USERDIR/font-height" 2>/dev/null)" != "$font_height" ]; then
    wine reg add 'HKCU\Console' /v FaceName /t REG_SZ /d 'Liberation Mono' /f >/dev/null 2>&1 &&
    wine reg add 'HKCU\Console' /v FontSize /t REG_DWORD /d $((font_height << 16)) /f >/dev/null 2>&1 &&
        echo "$font_height" > "$USERDIR/font-height"
fi

cd "$PLAYDIR" || exit 1
# wineconsole needs the full Windows path; it does not start in the current folder.
exec wineconsole "$(winepath -w "$PLAYDIR/$EXE")" "$@"
