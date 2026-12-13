#!/usr/bin/env bash
# Bump kodak-alaris-e1000 to the release advertised on the vendor download page,
# regenerate .SRCINFO and rebuild. The tarball filename carries the version and the
# vendor publishes no checksum, so the download is hashed locally.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"

pkg=kodak-alaris-e1000
page='https://www.kodakalaris.com/en/products/e1035-scanner'
base='https://assets.kodakalaris.com/docimaging/drivers/E1000_Drivers'

new=$(curl -fsSL "$page" \
  | grep -oE 'LinuxSoftware_E1000_v[0-9.]+\.x86_64\.deb\.tar\.gz' \
  | sort -uV | tail -1 \
  | sed -e 's/^LinuxSoftware_E1000_v//' -e 's/\.x86_64\.deb\.tar\.gz$//' || true)
[[ -n $new ]] || { echo "$pkg: no LinuxSoftware_E1000_v* link on $page" >&2; exit 1; }

old=$(grep -oP '^pkgver=\K.*' PKGBUILD)
if [[ $new == "$old" ]]; then
  echo "$pkg: $old is already the latest release"
  exit 0
fi

file=LinuxSoftware_E1000_v$new.x86_64.deb.tar.gz
curl -fL --retry 3 -o "$file" "$base/$file"
sum=$(sha256sum "$file" | cut -d' ' -f1)

sed -i \
  -e "s/^pkgver=.*/pkgver=$new/" \
  -e "s/^pkgrel=.*/pkgrel=1/" \
  -e "s/^sha256sums=.*/sha256sums=('$sum')/" \
  PKGBUILD

makepkg --printsrcinfo > .SRCINFO
echo "bumped $old -> $new, building (makepkg checks the new sum)"

makepkg -df --cleanbuild
