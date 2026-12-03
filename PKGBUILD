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

pkgver="8.3.0"
pkgrel=1
url="https://github.com/gene-git/ssl-mgr"

arch=(any)
license=(GPL-2.0-or-later)
depends=(
    'python>=3.14' 
    'python-cryptography' 
    'python-dnspython' 
    'python-tomli-w' 
    'python-dateutil' 
    'python-lockmgr>=2.1.0' 
    'python-pyconcurrent'
    'certbot'
    'bash'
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
sha512sums=('40074b31c7ab73a5f2ce7adcf5ef40af00e9f99f0ebade4bc5dc6fd0578c4243b1fc579075f957ae55d968722617f108a091b0ae5167da83c8d1ffe62d6e8c2d')

build() {
    cd "${_gitname}"
    ./scripts/do-build
}

package() {
    cd "${_gitname}"
    ./scripts/do-install ${pkgdir}
}
# vim:set ts=4 sts=4 sw=4 et:
