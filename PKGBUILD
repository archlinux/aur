# Maintainer: Adiker <https://github.com/Adiker>
# SPDX-License-Identifier: GPL-3.0-only
pkgname=lumalink
pkgver=0.3.0
pkgrel=1
pkgdesc='Desktop controller for Bluetooth Low Energy lights'
arch=('x86_64')
url='https://github.com/Adiker/LumaLink'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs' 'dbus' 'bluez' 'fontconfig' 'libxkbcommon-x11'
         'libxcursor' 'libxi' 'libxrandr' 'wayland' 'ttf-dejavu')
makedepends=('cargo' 'python' 'pkgconf')
source=("$url/releases/download/v0.3.0/lumalink-0.3.0.tar.gz")
sha256sums=('1ef30bf8f6b32b689d643063b389b85bfb11616f6823a8a9380da9752dd0968a')

build() {
    cd "lumalink-0.3.0"
    cargo build --release --frozen
}

package() {
    cd "lumalink-0.3.0"
    bash packaging/install.sh aur "$pkgdir"
}
