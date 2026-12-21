#!/usr/bin/bash
# Bumps PKGBUILD to the newest Tern build (or VERSION) and regenerates .SRCINFO.
# Usage: ./update.sh [VERSION]
#
# Version, build id and SHA-256 come from the public builds API, so nothing is
# downloaded here; makepkg downloads and checks the archive later.
set -euo pipefail
cd "$(dirname "$0")"

builds=$(curl -qgfsS https://build.stencil.so/api/products/tern/builds)

sel='.builds | max_by(.published_at)'
[[ -n ${1:-} ]] && sel='[.builds[] | select(.version == $v)] | max_by(.published_at)'
read -r version path sha256 < <(jq -er --arg v "${1:-}" "$sel"' |
	(.version) as $ver | .files[]
	| select(.platform == "linux" and .arch == "x86_64" and .kind == "archive")
	| "\($ver) \(.url) \(.sha256)"' <<<"$builds")

# url: /d/tern/<build>/Tern-<version>-linux-x86_64.tar.gz
build=$(basename "$(dirname "$path")")
[[ $path == "/d/tern/$build/Tern-$version-linux-x86_64.tar.gz" ]] ||
	{ echo "update.sh: unexpected file url $path" >&2; exit 1; }

current=$(sed -n 's/^pkgver=//p' PKGBUILD)
[[ $current == "$version" ]] && rel=$(sed -n 's/^pkgrel=//p' PKGBUILD) || rel=1

sed -i \
	-e "s/^pkgver=.*/pkgver=$version/" \
	-e "s/^pkgrel=.*/pkgrel=$rel/" \
	-e "s/^_build=.*/_build=$build/" \
	-e "s/^sha256sums=.*/sha256sums=('$sha256')/" \
	PKGBUILD
makepkg --printsrcinfo >.SRCINFO
echo "stencil-tern-bin $current -> $version ($build)"
