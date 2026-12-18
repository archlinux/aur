# Maintainer: Luis Martinez <aur at lmartinez dot dev>
# Contributor: Lex Black <autumn-wind@web.de>

pkgname=libdial
pkgver=2.7
pkgrel=1
pkgdesc="library needed by tzclock"
arch=(x86_64 armv7h aarch64)
url="https://theknight.co.uk"
license=(GPL-3.0-only)
depends=(gtk3)
provides=("$pkgname.so=2-64")
source=("$pkgname-$pkgver.tar.bz2::$url/releases/Source/$pkgname-$pkgver.tar.bz2")
sha256sums=('0d2a9b002f1a8e40f986a8d6dfe63f01bfe23eda3e8eee7fae7f10390aefeff5')

build() {
    cd "$pkgname-$pkgver/"
    ./configure --prefix=/usr
    make
}

package() {
    cd "$pkgname-$pkgver/"
    make DESTDIR="${pkgdir}" install
}
