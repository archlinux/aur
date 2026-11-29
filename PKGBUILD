# Maintainer: juanvel400 <me@juanvel400.com>
pkgname=rswc
pkgver=0.1.0
pkgrel=1
pkgdesc="a tiny utility to download files from the network"
arch=('x86_64')
url="https://sr.ht/~juanvel400/rswc"
license=('BSD-3-Clause')
depends=(openssl)
makedepends=(pkg-config meson ninja)
source=("https://dl.juanvel400.com/$pkgname/$pkgname-$pkgver.tar.xz")
sha256sums=('2cf3bedc2659bda6c6aacebfc13eca94f4bc5eb07e4112d35471431c367e51a1')

build() {
    cd "$pkgname-$pkgver"
    meson setup build \
        --prefix=/usr --sysconfdir=/etc --localstatedir=/var \
        --buildtype=release -Dwerror=false
    meson compile -C build
}

check() {
    cd "$pkgname-$pkgver"
    meson test -C build
}

package() {
    cd "$pkgname-$pkgver"
    meson install -C build --destdir="$pkgdir/"
}
