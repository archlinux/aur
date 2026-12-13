#!/bin/sh
# Launcher for Mage Guild (Lukos Software), run under Mono.
# The game reads and writes next to itself (Saves, Scenarios, Mods, options,
# scores), so each user gets a folder that links to the installed files and
# keeps everything they create.

GAMEDIR=${MAGEGUILD_GAMEDIR:-/opt/mageguild}
USERDIR=${XDG_DATA_HOME:-$HOME/.local/share}/mageguild

mkdir -p "$USERDIR/Saves" "$USERDIR/Scenarios" "$USERDIR/Mods" || exit 1

# Link the installed files, refreshed on each start so package updates apply.
# Files the user has replaced with real ones are left alone.
for f in "$GAMEDIR"/*; do
    t="$USERDIR/$(basename "$f")"
    if [ -L "$t" ] || [ ! -e "$t" ]; then
        ln -sfn "$f" "$t"
    fi
done

cd "$USERDIR" || exit 1
case "$(basename "$0")" in
    *editor*) exec mono "$USERDIR/MageGuild Level Editor.exe" "$@" ;;
    *)        exec mono "$USERDIR/MageGuild.exe" "$@" ;;
esac
