#!/bin/sh
# Run HelixScreen from the read-only package tree, keeping settings per user.
export HELIX_DATA_DIR=/opt/helixscreen
export HELIX_CONFIG_DIR="${HELIX_CONFIG_DIR:-${XDG_CONFIG_HOME:-$HOME/.config}/helixscreen}"
# The app takes its lock file before it creates this directory.
mkdir -p "$HELIX_CONFIG_DIR" || exit 1
exec /opt/helixscreen/bin/helix-screen "$@"
