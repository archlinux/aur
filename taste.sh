#!/bin/sh
# Updates are handled by pacman: disable the built-in updater, which uses npm.
if [ "$1" = update ]; then
    echo 'taste is managed by pacman, update it with your AUR helper.' >&2
    exit 1
fi
exec /usr/bin/node /usr/lib/taste/dist/index.mjs "$@"
