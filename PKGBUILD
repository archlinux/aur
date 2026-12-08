#
# Arch Linux PKGBUILD for wg-client
# This builds the latest release tag.
# git HEAD is also well tested.
#
# Maintainer: Gene C <arch@sapience.com>
# Contributor: 
# 
pkgname='wg-client'
pkgdesc='Linux Wireguard client (command line and gui)'
_gitname='wg-client'

pkgver="9.4.0"
pkgrel=1
url="https://github.com/gene-git/wg-client"

arch=(x86_64)
license=(GPL-2.0-or-later)

depends=(
    bash
    glibc
    hicolor-icon-theme
    libcap
    'python>=3.14'
    pyside6
    python-pyconcurrent
    py-cidr
    python-psutil
    python-dateutil
    sudo
    wireguard-tools
)

optdepends=(
    'sudo-rs: Alternative to sudo'
)

makedepends=(
    gcc
    git
    meson
    meson-python
    rsync
)
# Used by package : mkpkg
_mkpkg_depends=(
    'gcc>minor'
    'python>minor'
    'libcap>minor'
)

#
# Verifying Signed Tag
#   Add arch@sapience.com key to keyring then use the source line with "?signed"
#   Key available via keys/pgp, WKD or dowload from https://www.sapience.com/tech
#   Note that upstream release procedure requires every tagged release have new tag
#
validpgpkeys=( '7CCA1BA66669F3273DB52678E5B81343AB9809E1')   # Gene C <arch@sapience.com>

source=(
    "git+https://github.com/gene-git/${_gitname}#tag=${pkgver}"
    wg-client.tmpfiles
)
sha256sums=('27870b522252430281240d4d38cc3e81f1eda24aca699b34fe3a47ff6e422780'
            'a2d0d2d1f3e59157dbab2aacc213b2cfaf158a1578adc88a811b35afe2407f2f')

changelog="Changelog"

prepare() {
    cd "${_gitname}"
}

build() {
    cd "${_gitname}"

    ./scripts/do-build
}

package() {
    cd "${_gitname}"
    ./scripts/do-install ${pkgdir}

    chmod 750 "$pkgdir/etc/sudoers.d"

    install -Dm644 ../wg-client.tmpfiles "${pkgdir}"/usr/lib/tmpfiles.d/wg-client.conf
}
# vim:set ts=4 sts=4 sw=4 et:

