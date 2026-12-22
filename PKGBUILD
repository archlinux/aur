# Maintainer: Romain Sidhoum <romain@rsidhoum.fr>

pkgname=wfflet
pkgver=0.2.0
pkgrel=1
pkgdesc="CLI tool for manipulating logical formulas and proofs"
arch=('x86_64')
url="https://github.com/rsidhoum/wfflet"
license=('MIT')
depends=('glibc')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('94665b4f4bb57b9502c768b307ee220ebd960b9aef6d1f6ac0f23fcc2336d7ae')

build() {
    cd "$pkgname-$pkgver"
    make src/wfflet
}

package() {
    cd "$pkgname-$pkgver"

    install -Dm755 src/wfflet "$pkgdir/usr/bin/wfflet"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
