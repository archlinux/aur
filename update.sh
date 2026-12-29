#!/bin/bash
set -euo pipefail
source PKGBUILD

if [ "${pkgver}" == "${1}" ]; then
    echo "Same version as PKGBUILD; nothing to do"
    exit 0
fi

echo "Updating PKGBUILD file with latest upstream release"

# makepkg runs as nobody, which cannot write to the checkout (owned by the runner user): use a scratch dir
tmpdir=$(mktemp -d)
trap 'rm -rf "${tmpdir}"' EXIT
curl -fsSL -o "${tmpdir}/source.deb" "https://github.com/tscircuit/tscircuit-desktop/releases/download/v${1}/tscircuit-desktop-${1}-amd64.deb"
shasum=$(sha256sum "${tmpdir}/source.deb")

sed -i -e "s/^pkgver=.*/pkgver=${1}/" \
    -e "s/^pkgrel=.*/pkgrel=1/" \
    -e "s/^sha256sums=.*/sha256sums=('${shasum%% *}')/" PKGBUILD

cp PKGBUILD "${tmpdir}/"
chmod 777 "${tmpdir}"
(cd "${tmpdir}" && sudo -u nobody makepkg --printsrcinfo) > .SRCINFO
