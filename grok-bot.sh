#!/bin/sh
# Chromium bundles its own fontconfig (2.17) while Arch ships newer cache
# formats; skip the version check so it does not warn on every start.
export FONTCONFIG_NO_CHECK_CACHE_VERSION=1
exec "/opt/Grok Bot/grok-bot" "$@"