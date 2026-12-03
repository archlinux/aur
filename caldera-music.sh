#!/bin/sh
# Run the daemon from its real location so it finds the web app installed
# beside it. Config defaults to $XDG_CONFIG_HOME/caldera-music.
exec /usr/lib/caldera-music/bin/caldera-music "$@"
