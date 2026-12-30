#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-only
# Start the Huawei Share daemon on the LAN interface the phone is reachable on.
#
# Upstream auto-detection prefers Ethernet by interface-name order, which breaks
# multi-homed hosts (Ethernet and Wi-Fi on different subnets). Precedence:
#   1. HUASHARE_IFACE environment variable
#   2. ~/.config/huawei-share/interface (single interface name)
#   3. first wireless interface with an IPv4 address
#   4. interface carrying the lowest-metric default route
set -euo pipefail

ROOT="${HUASHARE_ROOT:-/usr/share/huawei-share-linux}"
cd "$ROOT"

pick_iface() {
    if [ -n "${HUASHARE_IFACE:-}" ]; then
        printf "%s\n" "$HUASHARE_IFACE"
        return 0
    fi
    local config="${XDG_CONFIG_HOME:-$HOME/.config}/huawei-share/interface"
    if [ -r "$config" ]; then
        local configured
        configured="$(tr -d "[:space:]" < "$config")"
        if [ -n "$configured" ]; then
            printf "%s\n" "$configured"
            return 0
        fi
    fi
    local wireless
    wireless="$(ip -4 -o addr show | awk '$2 ~ /^(wlp|wlo|wlx)/ && $4 ~ /^[0-9]+\./ {print $2; exit}')"
    if [ -n "$wireless" ]; then
        printf "%s\n" "$wireless"
        return 0
    fi
    ip -4 route show default 2>/dev/null | awk '{print $5; exit}'
}

IFACE="$(pick_iface)"
if [ -z "${IFACE:-}" ]; then
    echo "huawei-share-daemon: no suitable network interface found" >&2
    exit 1
fi
ADDR="$(ip -4 -o addr show dev "$IFACE" 2>/dev/null | awk '{print $4; exit}' | cut -d/ -f1)"
if [ -z "$ADDR" ]; then
    echo "huawei-share-daemon: no IPv4 address on $IFACE" >&2
    exit 1
fi
echo "huawei-share-daemon: binding $ADDR ($IFACE)"
exec /usr/bin/python3 -m huawei_share_linux daemon --name "$(uname -n)" --address "$ADDR" --prefix 24 "$@"
