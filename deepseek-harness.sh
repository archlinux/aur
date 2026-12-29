#!/usr/bin/bash
# SPDX-License-Identifier: 0BSD
set -euo pipefail

# Custom Electron/Chromium flags (one flag per line; lines starting with '#' are ignored).
# Examples for Wayland IME or forcing X11:
#   --enable-wayland-ime
#   --wayland-text-input-version=3
#   --ozone-platform=x11
XDG_CONFIG_HOME="${XDG_CONFIG_HOME:-$HOME/.config}"
FLAGS_FILE="${XDG_CONFIG_HOME}/deepseek-harness-flags.conf"

USER_FLAGS=()
if [[ -r "$FLAGS_FILE" ]]; then
    while IFS= read -r line || [[ -n "$line" ]]; do
        line="${line%$'\r'}"
        line="${line#"${line%%[![:space:]]*}"}"
        line="${line%"${line##*[![:space:]]}"}"
        [[ -z "$line" || "$line" == \#* ]] && continue
        USER_FLAGS+=("$line")
    done < "$FLAGS_FILE"
fi

SANDBOX_FLAGS=()
has_no_sandbox=0
for arg in "${USER_FLAGS[@]}" "$@"; do
    if [[ "$arg" == "--no-sandbox" ]]; then
        has_no_sandbox=1
        break
    fi
done
if [[ $has_no_sandbox -eq 0 ]] && ! unshare -Ur true 2>/dev/null; then
    printf 'deepseek-harness: warning: unprivileged user namespaces unavailable; falling back to --no-sandbox\n' >&2
    SANDBOX_FLAGS=(--no-sandbox)
fi

: "${ELECTRON_IS_DEV:=0}"
export ELECTRON_IS_DEV

exec /usr/lib/deepseek-harness/deepseek-harness "${SANDBOX_FLAGS[@]}" "${USER_FLAGS[@]}" "$@"
