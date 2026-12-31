#!/bin/bash
# Create or remove the network namespace that confines UU and the games it accelerates,
# and run programs inside it.
# INTERFACE and NAMESERVERS come from /etc/uuplugin-netns.conf via systemd.
set -euo pipefail

readonly ns=uu link=uu0 run=/run/uuplugin-netns lock=/run/uuplugin-netns.lock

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

# Whether a regular user's program runs in the namespace. UU and dhcpcd use system accounts.
in_use() {
  local pid uid
  for pid in $(ip netns pids "$ns" 2>/dev/null); do
    uid=$(sed -n 's/^Uid:[[:space:]]*\([0-9]*\).*/\1/p' "/proc/$pid/status" 2>/dev/null) || continue
    if (( ${uid:-0} >= 1000 )); then
      return 0
    fi
  done
  return 1
}

# Stop UU unless it is enabled at boot or something still needs it.
stop_if_unused() {
  local i
  # Every running "run" holds a shared lock, so only the last one gets this.
  flock --exclusive --nonblock 9 || return 0
  if systemctl is-enabled --quiet uuplugin.service 2>/dev/null ||
    ! systemctl is-active --quiet uuplugin-netns.service; then
    return 0
  fi
  # Helper processes may take a moment to exit after the main program.
  for (( i = 0; i < 10; i++ )); do
    if ! in_use; then
      # UU and the DHCP client require this unit, so they are stopped first.
      systemctl stop uuplugin-netns.service
      return
    fi
    sleep 1
  done
  echo "UU is left running: programs are still using it. To stop it:" \
    "sudo systemctl stop uuplugin uuplugin-netns" >&2 || :
}

# Run a command in the namespace as USER, with UU running for as long as it is needed.
# This stays root throughout, so stopping UU hours later needs no second password.
run() {
  local user=$1 child rc
  shift

  exec 9>"$lock"
  flock --shared 9
  trap stop_if_unused EXIT
  systemctl start uuplugin.service || die "could not start UU; see: journalctl -u uuplugin -u 'uuplugin-netns*'"

  # The host's resolv.conf may point at a loopback resolver, which the namespace
  # cannot reach, so the command gets the namespace's own copy.
  # Background jobs ignore SIGINT and SIGQUIT by default; restore them for the command.
  # shellcheck disable=SC2016
  env --default-signal=INT,QUIT \
    nsenter --net="/run/netns/$ns" -- \
    unshare --mount --propagation slave -- \
    sh -c 'mount --bind "$0" /etc/resolv.conf && exec "$@"' "$run/resolv.conf" \
    runuser -u "$user" -- "$@" <&0 9>&- &
  child=$!

  # Survive signals until the command has exited, so that UU is still cleaned up.
  # On a terminal, sudo and the kernel deliver INT, QUIT and HUP to the command too.
  trap 'kill -TERM "$child" 2>/dev/null || :' TERM
  trap : INT QUIT HUP
  while :; do
    rc=0
    wait "$child" || rc=$?
    if (( rc <= 128 )) || ! kill -0 "$child" 2>/dev/null; then
      break
    fi
  done
  exit "$rc"
}

case ${1:-} in
  up | down) "$1" ;;
  run)
    (( $# >= 3 )) || die "usage: $0 run USER COMMAND [ARGS...]"
    run "${@:2}"
    ;;
  *) die "usage: $0 up|down|run" ;;
esac
