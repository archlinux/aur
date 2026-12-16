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

pkgver="9.2.0"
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
sha512sums=('f32289227b7d4fd2d74186056114589a5e136f4479bf4c52322b5e3e1809568a0dbd969f8323641f8bdcc7090e625717e8bb19902f00fe8ef5f2cb8a34957826')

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
