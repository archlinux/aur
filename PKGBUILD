pkgname=wayloupe
pkgver=0.1.2
# The prebuilt package used this name through 0.1.2-2.
pkgrel=3
pkgdesc='Wayland screen magnifier with lens and fullscreen modes'
arch=('x86_64')
url='https://github.com/jmylchreest/wayloupe'
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('cargo')
conflicts=('wayloupe-bin' 'wayloupe-git')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('be9f9c66d25eafe5d711d44ce9eb2fc273c69a19935e36a5fd96f99f7b547c04')

prepare() {
    cd "$srcdir/$pkgname-$pkgver"
    cargo fetch --locked
}

build() {
    cd "$srcdir/$pkgname-$pkgver"
    cargo build --frozen --release --bin wayloupe --target-dir target
}

check() {
    cd "$srcdir/$pkgname-$pkgver"
    cargo test --frozen --release --target-dir target
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    install -Dm755 target/release/wayloupe "$pkgdir/usr/bin/wayloupe"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
