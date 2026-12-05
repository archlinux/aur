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

pkgver="8.4.0"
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
sha512sums=('7326279ce1ffaf9353e223b9055de56035d89054c8406890621936d843a1088fb1b25ced871b5c62af6d16496379de6bf18b0a5767443e40d17f4bd23b6ba8ba')

build() {
    cd "${_gitname}"
    ./scripts/do-build
}

package() {
    cd "${_gitname}"
    ./scripts/do-install ${pkgdir}
}
# vim:set ts=4 sts=4 sw=4 et:
