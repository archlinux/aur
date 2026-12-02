# Maintainer: LIghtJUNction <lightjunction@users.noreply.github.com>
pkgname=amber-term
pkgver=0.1.6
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
sha256sums=('954a18a2fce370fbf753b9ed9412f55dfa7ddfabcb6bc2ec3fe6b0ae7d3ccf0d')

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
