# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: © 2025-present  Gene C <arch@sapience.com>
#
# Arch Linux PKGBUILD for netcheck 
# This builds the latest release tag.
# git HEAD is also well tested.
#
# Maintainer: Gene C <arch@sapience.com>
# Contributor: 
# 
pkgname='netcheck'
pkgdesc='Check network connectivity'
_gitname='netcheck'

pkgver="1.13.0"
pkgrel=1
url="https://github.com/gene-git/netcheck"

arch=(any)
license=(GPL-2.0-or-later)

# To build docs uncommont sphinx/texlive
depends=(
    'python>3.14'
    python-dateutil
    python-matplotlib
    python-pandas
    python-pyconcurrent
    python-rich
)

makedepends=(
    git
    meson
    meson-python
    rsync
    bash
)

# Used by package : mkpkg
_mkpkg_depends=(
    'python>minor'
    'python-pyconcurrent>minor'
    'python-matplotlib>minor'
)

#
# Verifying Signed Tag
#   Add arch@sapience.com key to keyring then use the source line with "?signed"
#   Key available via keys/pgp, WKD or dowload from https://www.sapience.com/tech
#   Note that upstream release procedure requires every tagged release have new tag
#
validpgpkeys=( '7CCA1BA66669F3273DB52678E5B81343AB9809E1')   # Gene C

#source=("git+https://github.com/gene-git/${_gitname}#tag=${pkgver}?signed")
source=("git+https://github.com/gene-git/${_gitname}#tag=${pkgver}")
sha512sums=('81dac2417f6ac4a73cfa52286381f054d46dd6f1a0d59c6a4777f6ae863f2367101266c5a7b37820465b50d70721876bf68fc4d5b633b038c5897c13d4106f16')

build() {
    cd "${_gitname}"

    ./scripts/do-build
}

package() {
    cd "${_gitname}"

    ./scripts/do-install ${pkgdir}
}
