#!/bin/sh
# Packaged install: pacman updates the helper and its dependencies, not the helper itself.
export SLC_AUTO_UPDATE=0
exec /usr/bin/python /usr/lib/streaming-lan-cast/streaming-lan-cast-helper.py "$@"
