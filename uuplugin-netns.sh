#!/bin/bash
# Create or remove the network namespace that confines UU and the games it accelerates.
# INTERFACE and NAMESERVERS come from /etc/uuplugin-netns.conf via systemd.
set -euo pipefail

readonly ns=uu link=uu0 run=/run/uuplugin-netns

die() { echo "uuplugin-netns: $*" >&2; exit 1; }

is_wireless() { [[ -e /sys/class/net/$1/wireless ]]; }

# First wired Ethernet device holding a default route in the main table. TUN
# devices (proxies, VPNs) have a non-Ethernet type and are skipped.
detect_interface() {
  local dev
  while read -r dev; do
    if [[ $(<"/sys/class/net/$dev/type") == 1 ]] && ! is_wireless "$dev"; then
      echo "$dev"
      return
    fi
  done < <(ip -4 route show default table main | sed -n 's/.* dev \([^ ]*\).*/\1/p')
  return 1
}

# Stable per machine, so DHCP leases and the UU binding survive restarts.
mac_address() {
  local h
  h=$( (cat /etc/machine-id; echo uuplugin-netns) | sha256sum)
  echo "02:${h:0:2}:${h:2:2}:${h:4:2}:${h:6:2}:${h:8:2}"
}

up() {
  local dev=${INTERFACE:-} server
  if [[ -z $dev ]]; then
    dev=$(detect_interface) || die "no wired default route found; set INTERFACE in /etc/uuplugin-netns.conf"
  fi
  [[ -e /sys/class/net/$dev ]] || die "interface '$dev' does not exist"
  ! is_wireless "$dev" || die "'$dev' is wireless; macvlan needs a wired interface"

  for server in ${NAMESERVERS:-223.5.5.5}; do
    echo "nameserver $server"
  done > "$run/resolv.conf"

  ip netns add "$ns"
  trap down EXIT
  ip link add link "$dev" name "$link" address "$(mac_address)" netns "$ns" type macvlan mode bridge
  ip -n "$ns" link set lo up
  ip -n "$ns" link set "$link" up
  trap - EXIT
  echo "namespace '$ns' attached to $dev as $link ($(mac_address))"
}

down() {
  [[ -e /run/netns/$ns ]] || return 0
  # The kernel frees a namespace asynchronously, or not at all while a game still
  # runs in it. Delete the link first so its MAC is free for the next start.
  if ip -n "$ns" link show "$link" &>/dev/null; then
    ip -n "$ns" link del "$link"
  fi
  ip netns del "$ns"
}

case ${1:-} in
  up | down) "$1" ;;
  *) die "usage: $0 up|down" ;;
esac
