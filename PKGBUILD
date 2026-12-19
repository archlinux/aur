# Maintainer: nVjhNFGQWoBQEthk

_pkgname_base=redlib
_pkgname=$_pkgname_base-nachtalb
pkgname=$_pkgname-git
pkgver=2026.1123.1.r43.g2166a1c
pkgrel=1
pkgdesc='Private front-end for Reddit'
url='https://github.com/Nachtalb/redlib'
arch=('x86_64')
license=('AGPL-3.0')
makedepends=('cargo' 'git' 'clang')
provides=($_pkgname_base)
conflicts=($_pkgname_base $_pkgname)
source=("$_pkgname_base::git+$url")
sha256sums=('SKIP')
options=(!lto)

pkgver() {
	cd "$srcdir/$_pkgname_base"
	git describe --long --tags --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
	cd "$srcdir/$_pkgname_base"

	export RUST_TOOLCHAIN=stable

	cargo fetch --locked
}

build() {
	cd "$srcdir/$_pkgname_base"

	export RUST_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target

	cargo b -r
}

package() {
	cd "$srcdir/$_pkgname_base"

	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm755 target/release/redlib "$pkgdir/usr/bin/redlib"
	install -Dm644 contrib/redlib.service "$pkgdir/usr/lib/systemd/system/redlib.service"
	install -Dm644 contrib/redlib.conf "$pkgdir/etc/redlib.conf"
}
backup=('etc/redlib.conf')
