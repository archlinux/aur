# Maintainer: Adiker <https://github.com/Adiker>
# SPDX-License-Identifier: GPL-3.0-only
pkgname=lumalink
pkgver=0.4.2
pkgrel=1
pkgdesc='Desktop controller for Bluetooth Low Energy lights'
arch=('x86_64')
url='https://github.com/Adiker/LumaLink'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs' 'dbus' 'bluez' 'fontconfig' 'libxkbcommon-x11'
         'libxcursor' 'libxi' 'libxrandr' 'wayland' 'ttf-dejavu')
makedepends=('cargo' 'python' 'pkgconf')
source=("$url/releases/download/v0.4.2/lumalink-0.4.2.tar.gz")
sha256sums=('28a0dfe6f9ae5ff5492e2cde297441dcef6b8e36d7536968d81d6da7dd53d126')

build() {
    cd "lumalink-0.4.2"
    cargo build --release --frozen
}

package() {
    cd "lumalink-0.4.2"
    bash packaging/install.sh aur "$pkgdir"
}
