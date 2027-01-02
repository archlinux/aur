#!/bin/sh
# Updates are handled by pacman: disable the built-in updater, which uses npm.
if [ "$1" = update ]; then
    echo 'command-code is managed by pacman, update it with your AUR helper.' >&2
    exit 1
fi
export COMMANDCODE_SKIP_UPDATES=1
exec /usr/bin/node /usr/lib/command-code/node_modules/command-code/dist/index.mjs "$@"
