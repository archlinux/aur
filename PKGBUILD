# Maintainer: alpwrk <x at alpwrk dot cc>

pkgname=atrix
pkgver=0.1.0
pkgrel=1
pkgdesc="Unicode rain for the terminal with customizable character sets and colors"
arch=('x86_64')
url="https://github.com/alpwrk/atrix"
license=('GPL-3.0-or-later')
depends=('glibc' 'ncurses')
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('46bd5a6ce4e986a12acc2e9d6c7653c6bc18b25cfa8ac3e58d1c69c7285db957')

build() {
    cd "$pkgname-$pkgver"
    make
}

check() {
    cd "$pkgname-$pkgver"
    make check
}

package() {
    cd "$pkgname-$pkgver"
    make PREFIX=/usr DESTDIR="$pkgdir" install
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
}
