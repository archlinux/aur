pkgname=dam
pkgver=0.7.2
pkgrel=1
pkgdesc="Developer CLI for tracking, snapshotting, and restoring project state"
arch=('x86_64')
url="https://github.com/OneAM-Labs/dam"
license=('Apache-2.0')
depends=('glibc')
makedepends=('cargo')

source=("$pkgname-$pkgver.tar.gz::https://github.com/OneAM-Labs/dam/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('2da02fdc9d296ddd53306b1360d9266a342996de13180a506ea5147efcca4a4f')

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
