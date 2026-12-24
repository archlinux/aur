# Maintainer: Adiker <https://github.com/Adiker>
# SPDX-License-Identifier: GPL-3.0-only
pkgname=lumalink
pkgver=0.1.0
pkgrel=1
pkgdesc='Desktop controller for Bluetooth Low Energy lights'
arch=('x86_64')
url='https://github.com/Adiker/LumaLink'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs' 'dbus' 'bluez' 'fontconfig' 'libxkbcommon-x11'
         'libxcursor' 'libxi' 'libxrandr' 'wayland' 'ttf-dejavu')
makedepends=('cargo' 'python' 'pkgconf')
source=("$url/releases/download/v0.1.0/lumalink-0.1.0.tar.gz")
sha256sums=('2f3409af4b2fe70ac0891093f6e5af32cdcde7ecf9d4e9539921239907a0f6a3')

build() {
    cd "lumalink-0.1.0"
    cargo build --release --frozen
}

package() {
    cd "lumalink-0.1.0"
    bash packaging/install.sh aur "$pkgdir"
}
