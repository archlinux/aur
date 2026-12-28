#!/bin/sh
# Las versiones nuevas llegan por pacman, así que el launcher no se actualiza solo.
export FERRITE_SYSTEM_PACKAGE=1
exec /usr/lib/ferrite-launcher/ferrite-launcher "$@"
