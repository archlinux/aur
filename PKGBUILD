# Maintainer: Peter Varo <hello@petervaro.com>

pkgname=mucad
pkgver=0.7.0
pkgrel=1
pkgdesc='A declarative CAD programming language for everybody'
url='https://mucad.org'
source=("$pkgname-$pkgver.tar.gz::https://codeberg.org/mucad/mucad/archive/v$pkgver.tar.gz")
arch=('x86_64')
depends=('wayland')
license=(
    'AGPL-3.0-or-later'
    'MIT'
)
makedepends=('cargo')
sha256sums=('1b8300f027dac426c9a68954fcadffef7ec755b0ee89ed71ceb5f1234b38f7f9')

prepare() {
    cd "$srcdir/$pkgname"
    cargo fetch --locked --target "$(rustc -vV | sed -n 's|host: ||p')"
}

build() {
    cd "$srcdir/$pkgname"

    cargo build --frozen --release --target-dir target
    cargo build --package mucad-viewer --frozen --release --target-dir target
}

package() {
    cd "$srcdir/$pkgname"

    install -Dm755 target/release/mucad "$pkgdir/usr/bin/mucad"
    install -Dm755 target/release/mucad-viewer "$pkgdir/usr/bin/mucad-viewer"
    install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
