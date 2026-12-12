#!/bin/sh
# Launcher for Dungeon Fray, a 32-bit build from 2013 that bundles its own libraries.
# The game binary is left untouched; this only adjusts the environment it runs in.

gamedir=/opt/dungeonfray

# The bundled 2013 libasound cannot load the system's ALSA plugins (PipeWire/PulseAudio),
# which makes the game crash at start-up. Use the system's 32-bit libasound instead.
preload=/usr/lib32/libasound.so.2

# With lib32-sdl12-compat installed, run on modern SDL: fullscreen (F11) is scaled to the
# desktop instead of switching the monitor's video mode.
# Set DUNGEONFRAY_BUNDLED_SDL=1 to use the game's own SDL 1.2 instead.
if [ -z "$DUNGEONFRAY_BUNDLED_SDL" ] && [ -e /usr/lib32/libSDL-1.2.so.0 ]; then
    preload="$preload /usr/lib32/libSDL-1.2.so.0"
fi

export LD_PRELOAD="$preload${LD_PRELOAD:+ $LD_PRELOAD}"

cd "$gamedir" || exit 1
exec ./dungeonfray "$@"
