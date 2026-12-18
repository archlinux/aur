# Maintainer: juanvel400 <me@juanvel400.com>
pkgname=rswc
pkgver=0.2.0
pkgrel=1
pkgdesc="a tiny utility to download files from the network"
arch=('x86_64')
url="https://sr.ht/~juanvel400/rswc"
license=('BSD-3-Clause')
depends=(openssl)
makedepends=(pkg-config meson ninja)
source=("https://dl.juanvel400.com/$pkgname/$pkgname-$pkgver.tar.xz")
sha256sums=('e3cfb9c46fab5363e0673563058d6039aff0bfc50ef59c4e6fc5b1176014eea5')

build() {
    cd "$pkgname-$pkgver"
    meson setup build \
        --prefix=/usr --sysconfdir=/etc --localstatedir=/var \
        --libdir=lib --buildtype=release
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
