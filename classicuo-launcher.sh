#!/bin/sh
# The ClassicUO Launcher installs and updates the game client in the
# "ClassicUO" directory next to its own executable.  A system-wide install in
# /usr/lib is not writable for normal users, so the launcher would fail with
# EACCES while updating the client.  Run a per-user copy from a writable
# directory instead (the same layout used by the upstream portable archive).

set -eu

if [ -z "${HOME:-}" ]; then
  HOME=$(getent passwd "$(id -u)" | cut -d: -f6)
  export HOME
fi

src="/usr/lib/classicuo-launcher/ClassicUOLauncher"
dir="${CLASSICUO_LAUNCHER_DIR:-$HOME/ClassicUOLauncher}"
dst="$dir/ClassicUOLauncher"

mkdir -p -- "$dir"

# Refresh the copy after a package upgrade, but keep a newer copy produced by
# the launcher's own self-updater.
if [ ! -x "$dst" ] || [ "$src" -nt "$dst" ]; then
  tmp="$dst.tmp.$$"
  install -m755 -- "$src" "$tmp"
  mv -f -- "$tmp" "$dst"
fi

exec "$dst" "$@"
