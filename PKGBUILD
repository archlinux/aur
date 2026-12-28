# Maintainer: Adiker <https://github.com/Adiker>
# SPDX-License-Identifier: GPL-3.0-only
pkgname=lumalink
pkgver=0.4.3
pkgrel=1
pkgdesc='Desktop controller for Bluetooth Low Energy lights'
arch=('x86_64')
url='https://github.com/Adiker/LumaLink'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs' 'dbus' 'bluez' 'fontconfig' 'libxkbcommon-x11'
         'libxcursor' 'libxi' 'libxrandr' 'wayland' 'ttf-dejavu')
makedepends=('cargo' 'python' 'pkgconf')
source=("$url/releases/download/v0.4.3/lumalink-0.4.3.tar.gz")
sha256sums=('85657b61efbc91c6fd70a79ad918bdabf0420bb306baf29e2ed2b862173185fe')

build() {
    cd "lumalink-0.4.3"
    cargo build --release --frozen
}

package() {
    cd "lumalink-0.4.3"
    bash packaging/install.sh aur "$pkgdir"
}
