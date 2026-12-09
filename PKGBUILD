# SPDX-License-Identifier: GPL-2.0-or-later
# SPDX-FileCopyrightText: © 2023-present  Gene C <arch@sapience.com>
#
# Arch Linux PKGBUILD for ssl-mgr 
# This builds the latest release tag.
# git HEAD is also well tested.
#
# Maintainer: Gene C <arch@sapience.com>
# Contributor: 
# 
pkgname='ssl-mgr'
pkgdesc='Manage (re)new certificates and handle DANE TLSA key rollover'
_gitname='ssl-mgr'

pkgver="8.5.0"
pkgrel=1
url="https://github.com/gene-git/ssl-mgr"

arch=(any)
license=(GPL-2.0-or-later)
depends=(
    bash
    certbot 
    'python>=3.14' 
    python-cryptography
    python-dateutil
    python-dnspython
    python-lockmgr
    python-rich
    python-tomli-w
    pyconcurrent
)
optdepends=(
    'dns_tools: dnssec and dns server manager'
)

# To build docs uncommont sphinx/texlive
makedepends=(
    git
    meson
    meson-python
    rsync
)

_mkpkg_depends=(
    'python>minor'
    'python-dnspython>minor'
    'python-tomli-w>minor'
    'python-cryptography>minor'
    'python-dateutil>minor'
    'python-lockmgr>minor'
    'python-pyconcurrent>minor'
    'certbot>minor'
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
sha512sums=('e664205b56aff782d59f039d16058caad032be2ddeead7070f159193616dcb9b86423be6e99143b74145bc4c8fb7641b94180073d82b1fd181223b2969c4a9ad')

build() {
    cd "${_gitname}"
    ./scripts/do-build
}

package() {
    cd "${_gitname}"
    ./scripts/do-install ${pkgdir}
}
# vim:set ts=4 sts=4 sw=4 et:
