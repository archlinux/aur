#!/bin/sh
# Starts Discord Phoenix with the Sunbird runtime preloaded. Discord's files are untouched.
# --no-runtime starts it with only the access-gate part of the loader (no plugins),
# for Discord builds the plugin runtime doesn't support yet.
while [ "${1:-}" = --no-runtime ] || [ "${1:-}" = --gate-only ]; do
	export SUNBIRD_GATE_ONLY=1
	shift
done
export LD_PRELOAD="/usr/lib/discord-phoenix-sunbird/libphoenix.so${LD_PRELOAD:+:$LD_PRELOAD}"
exec /opt/discord-phoenix/discord-phoenix.AppImage "$@"
