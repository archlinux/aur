# Maintainer: Ben Westover <me@benthetechguy.net>

pkgname=rust2rpm-helper
pkgver=0.2.0
pkgrel=1
pkgdesc="Helper functionality for rust2rpm"
arch=('x86_64' 'i686' 'armv7h' 'aarch64')
url="https://pagure.io/fedora-rust/rust2rpm-helper"
license=('MIT')
depends=('libgcc' 'glibc')
makedepends=('cargo')
source=("https://codeberg.org/rust2rpm/rust2rpm-helper/archive/v$pkgver.tar.gz")
sha256sums=('c41effdb5f6a3e5b9d1aab895b0f64974bd51ba21e42305d5606047d469717bf')

prepare() {
	cd $pkgname

	if [ $CARCH = "armv7h" ]; then
		TARGET="armv7-unknown-linux-gnueabihf"
	else
		TARGET="$CARCH-unknown-linux-gnu"
	fi

	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target $TARGET
}

build() {
	cd $pkgname
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	cargo build --frozen --release --all-features
}

check() {
	cd $pkgname
	export RUSTUP_TOOLCHAIN=stable
	cargo test --frozen --all-features
}

package() {
	cd $pkgname
	install -Dm755 -t "$pkgdir/usr/bin/" "target/release/$pkgname"
}
