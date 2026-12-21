# Maintainer: Romain Sidhoum <romain@rsidhoum.fr>

pkgname=wfflet
pkgver=0.1.0
pkgrel=1
pkgdesc="CLI tool for manipulating logical formulas and proofs"
arch=('x86_64')
url="https://github.com/rsidhoum/wfflet"
license=('MIT')
depends=('glibc')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('26a3b038bf73e5b96b45c0e418e2af9d20c2138ecff1da6d2ef3a19195193753')

build() {
    cd "$pkgname-$pkgver"
    make wfflet
}

package() {
    cd "$pkgname-$pkgver"

    install -Dm755 src/wfflet "$pkgdir/usr/bin/wfflet"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
