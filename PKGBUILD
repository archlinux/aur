# Maintainer: Adiker <https://github.com/Adiker>
# SPDX-License-Identifier: GPL-3.0-only
pkgname=lumalink
pkgver=0.2.0
pkgrel=1
pkgdesc='Desktop controller for Bluetooth Low Energy lights'
arch=('x86_64')
url='https://github.com/Adiker/LumaLink'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs' 'dbus' 'bluez' 'fontconfig' 'libxkbcommon-x11'
         'libxcursor' 'libxi' 'libxrandr' 'wayland' 'ttf-dejavu')
makedepends=('cargo' 'python' 'pkgconf')
source=("$url/releases/download/v0.2.0/lumalink-0.2.0.tar.gz")
sha256sums=('5ae77a777de5068892ff0836a08bbea9dc966d1a4a8669caf7609eafd4031714')

build() {
    cd "lumalink-0.2.0"
    cargo build --release --frozen
}

package() {
    cd "lumalink-0.2.0"
    bash packaging/install.sh aur "$pkgdir"
}
