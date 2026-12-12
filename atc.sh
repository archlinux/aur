#!/bin/sh
# Runs the packaged wrapper against the pacman-managed jars in /usr/share/atc.
export ATC_CACHE_DIR=/usr/share/atc
exec /usr/lib/atc/atc "$@"
