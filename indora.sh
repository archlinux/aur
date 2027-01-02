#!/bin/sh
cd /usr/lib/indora || exit 1
exec /usr/bin/godot --main-pack /usr/lib/indora/Indora.pck "$@"
