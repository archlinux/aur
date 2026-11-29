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

pkgver="1.12.1"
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
sha512sums=('92b7b15f9771389f8f432f634681bdd9f67fa84716e1dd91c9473b60613ec1f0b8e91f234b40ede0a51fe0054f52d2f213035f9f1254dfe6a07e7f4edd096005')

build() {
    cd "${_gitname}"

    ./scripts/do-build
}

package() {
    cd "${_gitname}"

    ./scripts/do-install ${pkgdir}
}
