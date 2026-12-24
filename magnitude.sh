#!/usr/bin/bash
export MAGNITUDE_ICN_PATH="${MAGNITUDE_ICN_PATH:-/usr/lib/magnitude/inference/installation.json}"
exec /usr/lib/magnitude/cli/current/magnitude "$@"
