#!/bin/bash
# Update the package to the given version, or to the latest one on npm:
# sets pkgver, then regenerates package-lock.json, the checksums and .SRCINFO.
# With the current version, only the dependencies are refreshed (bump pkgrel by hand).
set -euo pipefail
cd "$(dirname "$(realpath "$0")")"

source ./PKGBUILD
version=${1:-$(npm view "$pkgname" version)}

workdir=$(mktemp -d)
trap 'rm -rf "$workdir"' EXIT
curl -fsSL "https://registry.npmjs.org/$pkgname/-/$pkgname-$version.tgz" |
    bsdtar -xf - -C "$workdir" package/package.json
mkdir "$workdir/lock"
_runtime_manifest "$workdir/package/package.json" > "$workdir/lock/package.json"
npm install --prefix "$workdir/lock" --package-lock-only --ignore-scripts --no-audit --no-fund

# Nothing is changed before this point, so that a failed download leaves the package intact
cp "$workdir/lock/package-lock.json" .
if [[ "$version" != "$pkgver" ]]; then
    sed -i "s/^pkgver=.*/pkgver=$version/; s/^pkgrel=.*/pkgrel=1/" PKGBUILD
fi
updpkgsums
makepkg --printsrcinfo > .SRCINFO
