#!/bin/sh
# sesh checks GitHub daily for a newer release and, for a binary outside
# Homebrew/Go/Nix, points at the releases page — advice that routes around
# pacman. Default the opt-out on; `SESH_NO_UPDATE_NOTIFIER=` (empty) re-enables
# it, since sesh treats any non-empty value as "disabled".
: "${SESH_NO_UPDATE_NOTIFIER=1}"
export SESH_NO_UPDATE_NOTIFIER
exec /usr/lib/sesh/sesh "$@"
