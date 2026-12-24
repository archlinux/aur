pkgname=dam
pkgver=0.7.0
pkgrel=1
pkgdesc="Developer CLI for tracking, snapshotting, and restoring project state"
arch=('x86_64')
url="https://github.com/OneAM-Labs/dam"
license=('Apache-2.0')
depends=('glibc')
makedepends=('cargo')

source=("$pkgname-$pkgver.tar.gz::https://github.com/OneAM-Labs/dam/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('4126fca3798f5a185b4e961e3bfd2523dd8cfa7d911d2876588887c0aff22c0c')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    cargo build --release --locked
}

package() {
    cd "$srcdir/$pkgname-$pkgver"

    install -Dm755 target/release/dam "$pkgdir/usr/bin/dam"

    if [[ -f LICENSE ]]; then
        install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    fi
}
