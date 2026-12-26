# Maintainer: Adiker <https://github.com/Adiker>
# SPDX-License-Identifier: GPL-3.0-only
pkgname=lumalink
pkgver=0.4.1
pkgrel=1
pkgdesc='Desktop controller for Bluetooth Low Energy lights'
arch=('x86_64')
url='https://github.com/Adiker/LumaLink'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs' 'dbus' 'bluez' 'fontconfig' 'libxkbcommon-x11'
         'libxcursor' 'libxi' 'libxrandr' 'wayland' 'ttf-dejavu')
makedepends=('cargo' 'python' 'pkgconf')
source=("$url/releases/download/v0.4.1/lumalink-0.4.1.tar.gz")
sha256sums=('d3c3ef704f1f7e5ebb0505f7288a8fe85504e8bba7ce6ca2424eb87db1d5f719')

build() {
    cd "lumalink-0.4.1"
    cargo build --release --frozen
}

package() {
    cd "lumalink-0.4.1"
    bash packaging/install.sh aur "$pkgdir"
}
