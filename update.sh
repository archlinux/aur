#!/usr/bin/env bash
# Bump PKGBUILD and .SRCINFO to the latest GitHub release.
set -euo pipefail
cd "$(dirname "$0")"

release=$(curl -fsSL https://api.github.com/repos/ShareX/ShareX-GPUI/releases/latest)
version=$(jq -r '.tag_name | ltrimstr("v")' <<<"$release")
current=$(sed -n 's/^pkgver=//p' PKGBUILD)

if [[ $version == "$current" ]]; then
  echo "Already up to date: $current"
  exit 0
fi

# Print the SHA-256 that GitHub publishes for a .deb asset; fail if there is none.
checksum() {
  jq -er --arg name "ShareX-$version-linux-$1.deb" \
    '.assets[] | select(.name == $name) | .digest // empty | ltrimstr("sha256:")' <<<"$release"
}

x64=$(checksum x64)
arm64=$(checksum arm64)

sed -i \
  -e "s/^pkgver=.*/pkgver=$version/" \
  -e "s/^pkgrel=.*/pkgrel=1/" \
  -e "s/^sha256sums_x86_64=.*/sha256sums_x86_64=('$x64')/" \
  -e "s/^sha256sums_aarch64=.*/sha256sums_aarch64=('$arm64')/" \
  PKGBUILD
makepkg --printsrcinfo >.SRCINFO

echo "Updated $current -> $version. Build and install with: makepkg -si"
