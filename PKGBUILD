pkgname=pass-gen
pkgver=1.0.1
pkgrel=1
pkgdesc="Password generator written in rust."
arch=('x86_64')
url='https://github.com/emte3nkaa/pass-gen'
license=('GPL-3.0-or-later')
depends=()
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::https://github.com/emte3nkaa/passgen/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('44e9975c77a9b3aa0f7a66d256107d2bff506b6d5616e0976baf5144cd2f4146')

build() {
	cd "$srcdir/passgen-$pkgver"
	cargo build --release --locked --offline
}

package() {
	cd "$srcdir/passgen-$pkgver"
	install -Dm755 target/release/pass-gen "$pkgdir/usr/bin/pass-gen"
}
