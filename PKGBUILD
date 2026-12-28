# Maintainer: Adiker <https://github.com/Adiker>
# SPDX-License-Identifier: GPL-3.0-only
pkgname=lumalink
pkgver=0.5.0
pkgrel=1
pkgdesc='Desktop controller for Bluetooth Low Energy lights'
arch=('x86_64')
url='https://github.com/Adiker/LumaLink'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs' 'dbus' 'bluez' 'fontconfig' 'libxkbcommon-x11'
         'libxcursor' 'libxi' 'libxrandr' 'wayland' 'ttf-dejavu')
makedepends=('cargo' 'python' 'pkgconf')
source=("$url/releases/download/v0.5.0/lumalink-0.5.0.tar.gz")
sha256sums=('8cd8a4c821aa745f76428bf3499dc513ae11755ef771cad995ba33c5d91047ee')

build() {
    cd "lumalink-0.5.0"
    cargo build --release --frozen
}

package() {
    cd "lumalink-0.5.0"
    bash packaging/install.sh aur "$pkgdir"
}
