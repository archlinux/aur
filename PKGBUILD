# Maintainer: LIghtJUNction <lightjunction@users.noreply.github.com>
pkgname=amber-term
pkgver=0.1.5
pkgrel=1
pkgdesc="Single-slot terminal hibernation capsule in pure x86_64 assembly (CRIU-backed)"
arch=('x86_64')
url="https://github.com/asmrsh/amber"
license=('MIT')
depends=('criu')
makedepends=('asmr' 'binutils')
provides=('amber')
conflicts=('amber')
install=amber-term.install
source=("amber-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('70a35bd24656ff1f1a52bca0fae8d52c83ed5163b097ba37cfa6fa7d95c5de19')

build() {
    cd "$srcdir/amber-$pkgver"
    asmr sync
    asmr build
}

package() {
    cd "$srcdir/amber-$pkgver"
    install -Dm755 .asmr/build/amber "$pkgdir/usr/bin/amber"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
