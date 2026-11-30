#!/usr/bin/env bash
set -euo pipefail

if ! command -v makepkg >/dev/null 2>&1; then
  echo "Error: makepkg is required (Arch Linux base-devel)." >&2
  exit 1
fi

cd "$(dirname "$0")"
makepkg -si
