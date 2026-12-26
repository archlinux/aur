# Maintainer: nVjhNFGQWoBQEthk

_pkgname=fluxgrove
pkgname=$_pkgname-git
pkgver=r41.2e6fe6d
pkgrel=1
pkgdesc='TUI client for Miniflux.'
url='https://github.com/gollyhatch/fluxgrove'
arch=('x86_64')
license=('GPL-3.0')
makedepends=('cargo' 'git')
provides=($_pkgname $pkgname)
conflicts=($_pkgname $pkgname)
source=("$_pkgname::git+$url")
sha256sums=('SKIP')
options=(!lto)

pkgver() {
	cd "$srcdir/$_pkgname"
	printf  "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
	cd "$srcdir/$_pkgname"

	export RUST_TOOLCHAIN=stable

	cargo fetch --locked
}

build() {
	cd "$srcdir/$_pkgname"

	export RUST_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target

	cargo b -r --all-features
}

check() {
	cd "$srcdir/$_pkgname"

	export RUST_TOOLCHAIN=stable

	cargo test --frozen --all-features
}

package() {
	cd "$srcdir/$_pkgname"

	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm755 target/release/fluxgrove "$pkgdir/usr/bin/fluxgrove"
}
