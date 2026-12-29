# Maintainer: Peter Varo <hello@petervaro.com>

pkgname=mucad
pkgver=0.7.1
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
sha256sums=('f20fa10ca5e279e04e634263a727650ad337f707008370ab6a45406134994d55')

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
