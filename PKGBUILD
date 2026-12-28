# Maintainer: Adiker <https://github.com/Adiker>
# SPDX-License-Identifier: GPL-3.0-only
pkgname=lumalink
pkgver=0.6.0
pkgrel=1
pkgdesc='Desktop controller for Bluetooth Low Energy lights'
arch=('x86_64')
url='https://github.com/Adiker/LumaLink'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs' 'dbus' 'bluez' 'fontconfig' 'libxkbcommon-x11'
         'libxcursor' 'libxi' 'libxrandr' 'wayland' 'ttf-dejavu')
makedepends=('cargo' 'python' 'pkgconf')
source=("$url/releases/download/v0.6.0/lumalink-0.6.0.tar.gz")
sha256sums=('f56ebe25aaf1a8524e89008e395658c7960d99fe6ad754320d32ceaa25fd8bd6')

build() {
    cd "lumalink-0.6.0"
    cargo build --release --frozen
}

package() {
    cd "lumalink-0.6.0"
    bash packaging/install.sh aur "$pkgdir"
}
