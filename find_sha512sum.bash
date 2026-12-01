#!/usr/bin/env bash
# Are you on a system without Arch / pacman-contrib? Yeah, that's a mood. This
# script just downloads the source and checks the sha512sum for it.

for command in sha512sum curl; do
  if ! command -v "$command" >/dev/null; then
    echo "$command not found on path" >&2
    exit 1
  fi
done

set -euo pipefail

. PKGBUILD

for s in "${source[@]}"; do
  case "$s" in
  http*)
    printf "%s\n  " "$s"
    curl -sSL "$s" | sha512sum
    ;;
  *)
    echo "Skipping $s" >&2
    ;;
  esac
done
