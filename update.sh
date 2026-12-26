#!/bin/bash
# Tracks the latest Streaming LAN Cast release tag (the helper version is the tag). Updates
# PKGBUILD/.SRCINFO if it changed, builds to verify, and commits.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"

pkgbuild="PKGBUILD"
repo="fabriziosantidev/streaming-lan-cast"

if [[ -n "$(git status --porcelain --untracked-files=no)" ]]; then
	echo "Working tree not clean, aborting" >&2
	exit 1
fi

latest_tag=$(curl -fsSL "https://api.github.com/repos/$repo/releases/latest" | jq -r '.tag_name // empty')
latest_ver=${latest_tag#v}
if [[ ! "$latest_ver" =~ ^[0-9]+(\.[0-9]+)*$ ]]; then
	echo "Could not read a valid release tag from GitHub (got '$latest_tag')" >&2
	exit 1
fi

current_ver=$(awk -F= '/^pkgver=/{print $2}' "$pkgbuild")
if [[ "$latest_ver" == "$current_ver" ]]; then
	echo "Already up to date ($current_ver)"
	exit 0
fi

echo "Updating $current_ver -> $latest_ver"
sed -i -e "s/^pkgver=.*/pkgver=$latest_ver/" -e "s/^pkgrel=.*/pkgrel=1/" "$pkgbuild"
updpkgsums
makepkg --printsrcinfo >.SRCINFO

echo "Verifying build"
makepkg -f --clean
rm -f ./*.tar.gz
rm -rf pkg src

git add "$pkgbuild" .SRCINFO
git commit -m "Update to $latest_ver-1"

echo "Updated to $latest_ver-1 and committed."

# Exit code 10 tells check-and-push-aur.sh that a new version was built and committed
# (0 = already up to date, anything else = error). The built package is left in place for it to install.
exit 10
