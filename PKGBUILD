pkgname=pass-gen
pkgver=1.0.2
pkgrel=1
pkgdesc="Password generator written in rust."
arch=('x86_64')
url='https://github.com/emte3nkaa/passgen'
license=('GPL-3.0-or-later')
depends=()
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::https://github.com/emte3nkaa/passgen/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('3a4384fb48cb1b3f2df21eb67c83269286a6a096e12285aea6b53c49ff81b370')

build() {
	cd "$srcdir/passgen-$pkgver"
	cargo build --release --locked --offline
}

package() {
	cd "$srcdir/passgen-$pkgver"
	install -Dm755 target/release/pass-gen "$pkgdir/usr/bin/pass-gen"
}
