# Maintainer: Adiker <https://github.com/Adiker>
# SPDX-License-Identifier: GPL-3.0-only
pkgname=lumalink
pkgver=0.4.0
pkgrel=1
pkgdesc='Desktop controller for Bluetooth Low Energy lights'
arch=('x86_64')
url='https://github.com/Adiker/LumaLink'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs' 'dbus' 'bluez' 'fontconfig' 'libxkbcommon-x11'
         'libxcursor' 'libxi' 'libxrandr' 'wayland' 'ttf-dejavu')
makedepends=('cargo' 'python' 'pkgconf')
source=("$url/releases/download/v0.4.0/lumalink-0.4.0.tar.gz")
sha256sums=('9fa39de2e12b5d0ba47f29f1ed9769e4610f2c572cc64747ef06bd9e5b34e620')

build() {
    cd "lumalink-0.4.0"
    cargo build --release --frozen
}

package() {
    cd "lumalink-0.4.0"
    bash packaging/install.sh aur "$pkgdir"
}
