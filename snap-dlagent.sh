#!/bin/bash
# makepkg DLAGENT for snap://api.snapcraft.io/v2/snaps/info/<name>
# Resolves the latest stable amd64 revision and downloads it.
set -euo pipefail

url="${1}"
output="${2}"

resolved_url=$(curl -fsSL -H 'Snap-Device-Series: 16' \
  "https://${url#snap://}?architecture=amd64&fields=download" |
  grep -o '"url":"https://[^"]*"' | head -n1 | cut -d'"' -f4)

if [[ -z "${resolved_url}" ]]; then
  echo "Unable to resolve snap download URL from ${url}" >&2
  exit 1
fi

curl -fL -C - "${resolved_url}" -o "${output}"
