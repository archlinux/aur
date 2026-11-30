#!/bin/bash
# Checks the loader version Sunbird publishes, updates PKGBUILD/.SRCINFO if it
# changed (pkgver is the loader version, "-" turned into "_"), and commits.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"

pkgbuild="PKGBUILD"

if [[ -n "$(git status --porcelain --untracked-files=no)" ]]; then
	echo "Working tree not clean, aborting" >&2
	exit 1
fi

loader=$(curl -fsSL https://assets.sunbird.tools/version.json | sed -n 's/.*"loader": *"\([^"]*\)".*/\1/p')
if [[ -z "$loader" ]]; then
	echo "Could not read loader version from sunbird.tools" >&2
	exit 1
fi
new_ver=${loader//-/_}
current_ver=$(awk -F= '/^pkgver=/{print $2}' "$pkgbuild")

if [[ "$new_ver" == "$current_ver" ]]; then
	echo "Already up to date (pkgver=$current_ver)"
	exit 0
fi

echo "Updating $current_ver -> $new_ver"

workdir=$(mktemp -d)
trap 'rm -rf "$workdir"' EXIT
curl -fsSL -o "$workdir/libphoenix.so" https://assets.sunbird.tools/plugins/libphoenix-linux-x86_64.so
sha256=$(sha256sum "$workdir/libphoenix.so" | cut -d' ' -f1)

sed -i \
	-e "s/^pkgver=.*/pkgver=$new_ver/" \
	-e "s/^pkgrel=.*/pkgrel=1/" \
	-e "/^sha256sums=/s/'[0-9a-f]*'/'$sha256'/" \
	"$pkgbuild"

makepkg --printsrcinfo >.SRCINFO

echo "Verifying build"
makepkg -f --clean --nodeps
rm -f ./*.pkg.tar.* ./*.so
rm -rf pkg src

git add "$pkgbuild" .SRCINFO
git commit -m "Update to $new_ver"

echo "Updated to $new_ver and committed."
