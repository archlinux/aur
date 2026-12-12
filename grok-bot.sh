#!/usr/bin/env bash
# Chromium bundles an older fontconfig than Arch; skip the cache version warning.
export FONTCONFIG_NO_CHECK_CACHE_VERSION=1

XDG_CONFIG_HOME="${XDG_CONFIG_HOME:-$HOME/.config}"
FLAGS_FILE="$XDG_CONFIG_HOME/grok-bot-flags.conf"

USER_FLAGS=()
if [[ -r "$FLAGS_FILE" ]]; then
    while IFS= read -r line; do
        [[ "$line" =~ ^[[:space:]]*(#|$) ]] && continue
        # shellcheck disable=SC2206
        USER_FLAGS+=($line)
    done < "$FLAGS_FILE"
fi

exec "/opt/Grok Bot/grok-bot" "${USER_FLAGS[@]}" "$@"
