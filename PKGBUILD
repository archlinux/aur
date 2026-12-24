# Maintainer: Adiker <https://github.com/Adiker>
# SPDX-License-Identifier: GPL-3.0-only
pkgname=lumalink
pkgver=0.1.1
pkgrel=1
pkgdesc='Desktop controller for Bluetooth Low Energy lights'
arch=('x86_64')
url='https://github.com/Adiker/LumaLink'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs' 'dbus' 'bluez' 'fontconfig' 'libxkbcommon-x11'
         'libxcursor' 'libxi' 'libxrandr' 'wayland' 'ttf-dejavu')
makedepends=('cargo' 'python' 'pkgconf')
source=("$url/releases/download/v0.1.1/lumalink-0.1.1.tar.gz")
sha256sums=('5b352e07f95229f0323ea8558a655380de29f233f51be490effd362dda4273be')

build() {
    cd "lumalink-0.1.1"
    cargo build --release --frozen
}

package() {
    cd "lumalink-0.1.1"
    bash packaging/install.sh aur "$pkgdir"
}
