# Maintainer: nVjhNFGQWoBQEthk

pkgname=grep-app-cli
pkgver=0.1.6
pkgrel=1
pkgdesc='CLI for grep.app — search code across 1M+ public GitHub repos with syntax highlighting'
url='https://github.com/sudosubin/grep-app-cli'
arch=('x86_64')
license=('MIT')
makedepends=('cargo')
provides=($pkgname)
conflicts=($pkgname)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('455c609c183d69dab346d4ee571a9ff9cb3230227be5db95ed28aa81f0228bb6')
options=(!lto)

prepare() {
	cd "$srcdir/$pkgname-$pkgver"

	export RUST_TOOLCHAIN=stable

	cargo fetch --locked
}

build() {
	cd "$srcdir/$pkgname-$pkgver"

	export RUST_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target

	cargo b -r --all-features
}

check() {
	cd "$srcdir/$pkgname-$pkgver"

	export RUST_TOOLCHAIN=stable

	cargo test --frozen --all-features
}

package() {
	cd "$srcdir/$pkgname-$pkgver"

	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm755 target/release/grep-app-cli "$pkgdir/usr/bin/grep-app-cli"
}
