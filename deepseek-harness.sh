#!/usr/bin/env bash
set -euo pipefail

flags_file="${XDG_CONFIG_HOME:-$HOME/.config}/deepseek-harness-flags.conf"
user_flags=()
if [[ -r "$flags_file" ]]; then
    while IFS= read -r line; do
        [[ -z "$line" || "$line" == \#* ]] && continue
        user_flags+=("$line")
    done < "$flags_file"
fi

exec /usr/lib/deepseek-harness/deepseek-harness --ozone-platform-hint=auto "${user_flags[@]}" "$@"
