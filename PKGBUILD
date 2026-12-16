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

pkgver="9.0.2"
pkgrel=1
url="https://github.com/gene-git/ssl-mgr"

arch=(any)
license=(GPL-2.0-or-later)
depends=(
    bash
    certbot
    openssl
    'python>=3.14'
    python-cryptography
    python-dateutil
    python-dnspython
    python-lockmgr
    python-pyconcurrent
    python-rich
    python-rich-argparse
    python-ruamel-yaml
    rsync
)
optdepends=(
    'dns_tools: dnssec and dns server manager'
    'openssh: copy certs to remote servers and http-01 tokens to remote web servers'
)
checkdepends=(
    python-pytest
)

makedepends=(
    git
    meson
)

_mkpkg_depends=(
    'python>minor'
    'python-dnspython>minor'
    'python-ruamel-yaml>minor'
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
sha512sums=('f249cc988d22972d38f5bcadb4dbdd85bb18aa44bd3f213ec5700891fde8fc85b1e7fb0d2ac3a7d81cd2314b07f2676ad0995b19497f49a66bdb3709d98ffd33')

build() {
    cd "${_gitname}"
    ./scripts/do-build
}

check() {
    cd "${_gitname}"
    ./scripts/run-tests build/release --print-errorlogs
}

package() {
    cd "${_gitname}"
    ./scripts/do-install "${pkgdir}"
}
# vim:set ts=4 sts=4 sw=4 et:
