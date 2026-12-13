#!/bin/sh
# Launcher for The Ground Gives Way (by BtS, www.thegroundgivesway.com) under Wine.
#
# The game is a Windows console program. It runs full screen in xterm: Wine
# passes its output straight to the terminal, which is much quicker than Wine's
# own console window (that one waits 50 ms before showing anything new). The
# game always draws 92x38 characters and crashes in anything smaller than about
# 91x37, so the launcher picks the largest font that fits 92x38 on the screen and
# only starts the game once the terminal really has that size.
#
# The game keeps its saves (slot0, slot1, ...) and settings (TGGW.ini) next to
# its program, and /opt is read-only, so each user gets their own folder in
# ~/.local/share/tggw/game whose files link to the installed game. The game's
# own Wine prefix lives in ~/.local/share/tggw/wine, apart from ~/.wine.
#
# Settings (environment variables):
#   TGGW_FONT_SIZE=N    font size in pixels (default: the largest that fits)
#   TGGW_WINDOWED=1     open a 92x38 window instead of full screen
#   TGGW_WINECONSOLE=1  use Wine's console window instead of xterm (slower)

GAMEDIR=${TGGW_GAMEDIR:-/opt/tggw}
USERDIR=${XDG_DATA_HOME:-$HOME/.local/share}/tggw
PLAYDIR=$USERDIR/game
EXE="The Ground Gives Way.exe"
COLS=92
ROWS=38
case $0 in /*) SELF=$0 ;; *) SELF=$PWD/$0 ;; esac
FONT="Liberation Mono"

export WINEPREFIX="${TGGW_WINEPREFIX:-$USERDIR/wine}"
export WINEDEBUG="${WINEDEBUG:--all}"
# A console game needs neither Wine Mono nor Wine Gecko: don't offer to install them.
export WINEDLLOVERRIDES="mscoree=;mshtml=${WINEDLLOVERRIDES:+;$WINEDLLOVERRIDES}"

# Inside xterm: wait for the window to settle at its final size. If it holds
# 92x38, start the game; otherwise report the size to the launcher and quit.
if [ "$1" = "--in-terminal" ]; then
    report=$2
    prev=""; same=0; i=0
    while [ $i -lt 60 ] && [ $same -lt 4 ]; do
        size=$(stty size 2>/dev/null)
        if [ "$size" = "$prev" ]; then same=$((same + 1)); else same=0; prev=$size; fi
        sleep 0.05; i=$((i + 1))
    done
    set -- $size
    if [ "${1:-0}" -lt $ROWS ] || [ "${2:-0}" -lt $COLS ]; then
        echo "$1 $2" > "$report"
        exit 0
    fi
    cd "$PLAYDIR" || exit 1
    # The batch file names the console first: started without a title, the game
    # copies garbage into it, which then shows up as junk on the screen.
    exec wine cmd /c tggw.bat
fi

mkdir -p "$PLAYDIR" || exit 1
for f in "$GAMEDIR"/*; do
    t="$PLAYDIR/$(basename "$f")"
    # Refresh links (after an upgrade too), but never replace a real file.
    if [ -L "$t" ] || [ ! -e "$t" ]; then ln -sfn "$f" "$t"; fi
done
printf '@title The Ground Gives Way\r\n@"%s" %%*\r\n' "$EXE" > "$PLAYDIR/tggw.bat"

if [ ! -d "$WINEPREFIX/drive_c" ]; then
    echo "Setting up a Wine prefix for The Ground Gives Way (first run only)..." >&2
    wineboot -i >/dev/null 2>&1
fi

if [ -n "$TGGW_WINECONSOLE" ] || ! command -v xterm >/dev/null 2>&1; then
    cd "$PLAYDIR" || exit 1
    # wineconsole needs the full Windows path; it does not start in the current folder.
    exec wineconsole "$(winepath -w "$PLAYDIR/$EXE")"
fi

# The font size: given, remembered from last time on this screen, or a first
# guess from the screen height (Liberation Mono rows are about 1.25 x its size).
screen=$(xprop -root _NET_DESKTOP_GEOMETRY 2>/dev/null | sed -n 's/.*= *//p' | tr -d ' ')
cache=$USERDIR/font-size
px=${TGGW_FONT_SIZE:-}
if [ -z "$px" ] && [ -n "$screen" ] && [ "$(cut -d' ' -f1 "$cache" 2>/dev/null)" = "$screen" ]; then
    px=$(cut -d' ' -f2 "$cache")
fi
if [ -z "$px" ]; then
    height=${screen#*,}
    case $height in ''|*[!0-9]*) height=768 ;; esac
    px=$(( height * 4 / (ROWS * 5) ))
fi
case $px in ''|*[!0-9]*) px=16 ;; esac

if [ -n "$TGGW_WINDOWED" ]; then mode=""; else mode="-fullscreen"; fi
# Wine passes terminal arrow keys on without the "enhanced key" mark, so the
# game's 2008 curses library takes them for number pad keys and ignores them.
# Have xterm send the game's vi keys (k j h l) for the arrow keys instead.
ARROWS='#override <Key>Up: string("k")\n<Key>Down: string("j")\n<Key>Left: string("h")\n<Key>Right: string("l")\n<Key>KP_Up: string("k")\n<Key>KP_Down: string("j")\n<Key>KP_Left: string("h")\n<Key>KP_Right: string("l")'

report=$(mktemp "${TMPDIR:-/tmp}/tggw.XXXXXX") || exit 1
trap 'rm -f "$report"' EXIT

tries=0
while [ $tries -lt 6 ]; do
    : > "$report"
    xterm $mode -geometry ${COLS}x${ROWS} -class TGGW -T "The Ground Gives Way" \
        -bg black -fg '#c0c0c0' -fa "$FONT:pixelsize=$px" -xrm "*VT100.translations: $ARROWS" \
        ${TGGW_XTERM_ARGS:-} \
        -e /bin/sh "$SELF" --in-terminal "$report"
    if [ ! -s "$report" ]; then
        # The game ran. Remember the font size for this screen.
        [ -n "$screen" ] && [ -z "$TGGW_FONT_SIZE" ] && echo "$screen $px" > "$cache"
        exit 0
    fi
    # Too small: scale the font down by what was missing and try again.
    read -r rows cols < "$report"
    by_rows=$(( px * rows / ROWS )); by_cols=$(( px * cols / COLS ))
    new=$(( by_rows < by_cols ? by_rows : by_cols ))
    [ "$new" -ge "$px" ] && new=$((px - 1))
    if [ "$new" -lt 6 ]; then
        echo "tggw: the screen is too small for the game's 92x38 characters." >&2
        exit 1
    fi
    px=$new; tries=$((tries + 1))
done
echo "tggw: could not find a font size that fits the game on this screen." >&2
exit 1
