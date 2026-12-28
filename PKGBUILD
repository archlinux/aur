# Maintainer: Adiker <https://github.com/Adiker>
# SPDX-License-Identifier: GPL-3.0-only
pkgname=lumalink
pkgver=0.4.4
pkgrel=1
pkgdesc='Desktop controller for Bluetooth Low Energy lights'
arch=('x86_64')
url='https://github.com/Adiker/LumaLink'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs' 'dbus' 'bluez' 'fontconfig' 'libxkbcommon-x11'
         'libxcursor' 'libxi' 'libxrandr' 'wayland' 'ttf-dejavu')
makedepends=('cargo' 'python' 'pkgconf')
source=("$url/releases/download/v0.4.4/lumalink-0.4.4.tar.gz")
sha256sums=('6d5d9861cfda41a29ffa8bb871a11718f417dc93d85908ba7e294c4a191718db')

build() {
    cd "lumalink-0.4.4"
    cargo build --release --frozen
}

package() {
    cd "lumalink-0.4.4"
    bash packaging/install.sh aur "$pkgdir"
}
