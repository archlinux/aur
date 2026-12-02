# Maintainer: LIghtJUNction <lightjunction@users.noreply.github.com>
pkgname=amber-term
pkgver=0.1.1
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
sha256sums=('2c362cf63ab8a10608f4da851e70b6228049e424621efc480b23a7c611a05fe1')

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
