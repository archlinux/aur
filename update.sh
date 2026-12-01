#!/bin/bash
# Checks GitHub for a newer Pomme Launcher release, updates PKGBUILD/.SRCINFO
# accordingly, and commits the result. Meant to be run periodically (e.g.
# from cron or a CI schedule) from within this repo.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"

repo="PommeMC/Client"
pkgbuild="PKGBUILD"

if [[ -n "$(git status --porcelain --untracked-files=no)" ]]; then
	echo "Working tree not clean, aborting" >&2
	exit 1
fi

current_ver=$(awk -F= '/^pkgver=/{print $2}' "$pkgbuild")

latest_tag=$(curl -fsSL "https://api.github.com/repos/$repo/releases" \
	| jq -r '[.[] | select(.tag_name | startswith("launcher-v"))][0].tag_name // empty' \
	| sed -E 's/^launcher-v//')

if [[ -z "$latest_tag" ]]; then
	echo "Could not determine latest launcher release tag" >&2
	exit 1
fi

if [[ "$latest_tag" == "$current_ver" ]]; then
	echo "Already up to date (pkgver=$current_ver)"
	exit 0
fi

echo "Updating $current_ver -> $latest_tag"

workdir=$(mktemp -d)
trap 'rm -rf "$workdir"' EXIT

sed -i \
	-e "s/^pkgver=.*/pkgver=${latest_tag}/" \
	-e "s/^pkgrel=.*/pkgrel=1/" \
	"$pkgbuild"

# Downloads every source (the .deb, LICENSE, THIRD_PARTY_LICENSES.md) and rewrites the checksums.
SRCDEST="$workdir" updpkgsums

makepkg --printsrcinfo > .SRCINFO

echo "Verifying build"
makepkg -f --clean
rm -f ./*.pkg.tar.* ./*.deb
rm -rf pkg src

git add "$pkgbuild" .SRCINFO
git commit -m "Update to v${latest_tag}"

echo "Updated to v${latest_tag} and committed."
