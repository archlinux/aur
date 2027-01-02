#!/bin/sh
# pacman owns updates: skip upstream's version check, which advertises 'auggie upgrade'
export PI_SKIP_VERSION_CHECK="${PI_SKIP_VERSION_CHECK-1}"
exec /usr/bin/node /usr/lib/auggie/auggie-v2.mjs "$@"
