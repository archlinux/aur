#!/bin/sh
export ELECTRON_FORCE_IS_PACKAGED=1
exec /usr/bin/electron43 /usr/lib/zalo "$@"
