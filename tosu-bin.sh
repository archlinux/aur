#!/usr/bin/env bash

XDG_CONFIG_HOME=${XDG_CONFIG_HOME:-~/.config}
TOSU_USER_FLAGS=()

# Allow users to override command-line options
if [[ -f $XDG_CONFIG_HOME/tosu-flags.conf ]]; then
    # One argument per flag. "--name value" stays together: tosu reads the value
    # only from the same argument, and a bare --update turns its self-updater on.
    mapfile -t TOSU_USER_FLAGS < <(sed -E 's/#.*//; s/^[[:space:]]+//; s/[[:space:]]+$//; /^$/d; s/[[:space:]]+-/\n-/g' "$XDG_CONFIG_HOME"/tosu-flags.conf)
fi

# Launch
exec /opt/tosu/tosu --update=false "$@" "${TOSU_USER_FLAGS[@]}"
