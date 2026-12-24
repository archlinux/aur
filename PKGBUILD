# Maintainer: Adiker <https://github.com/Adiker>
# SPDX-License-Identifier: GPL-3.0-only
pkgname=lumalink-git
pkgver=0.2.0.r0.g2c736096d0
pkgrel=1
pkgdesc='Desktop controller for Bluetooth Low Energy lights (development version)'
arch=('x86_64')
url='https://github.com/Adiker/LumaLink'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs' 'dbus' 'bluez' 'fontconfig' 'libxkbcommon-x11'
         'libxcursor' 'libxi' 'libxrandr' 'wayland' 'ttf-dejavu')
makedepends=('git' 'cargo' 'python' 'pkgconf')
provides=("lumalink=$pkgver")
conflicts=('lumalink')
source=("lumalink::git+$url.git#branch=main")
sha256sums=('SKIP')

pkgver() {
    cd lumalink
    git describe --tags --long --match 'v[0-9]*' --abbrev=10 |
        sed -E 's/^v//;s/-([0-9]+)-g([0-9a-f]+)$/.r\1.g\2/;s/-/./g'
}

prepare() {
    cd lumalink
    git rev-parse HEAD > REVISION
    # The offline license inventory reads the same versioned crates as release builds.
    mkdir -p .cargo
    cargo vendor --locked --versioned-dirs vendor > .cargo/vendor.toml
}

build() {
    cd lumalink
    cargo --config .cargo/vendor.toml build --release --frozen
}

package() {
    cd lumalink
    bash packaging/install.sh aur "$pkgdir"
}
