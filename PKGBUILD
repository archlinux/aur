# Maintainer: Agil Mammadov <mammadovagil@proton.me>
pkgname=ripencli
pkgver=2.1.4
pkgrel=1
pkgdesc="Interactive dependency updater for npm, pnpm, yarn, and bun"
arch=('x86_64' 'aarch64')
url="https://ripencli.vercel.app/"
license=('LGPL-2.1-or-later')
depends=('glibc' 'libgcc')
makedepends=(cargo)
provides=('ripen')
conflicts=('ripen')
options=('!lto' '!debug')
source=("$pkgname-$pkgver.crate::https://static.crates.io/crates/$pkgname/$pkgname-$pkgver.crate")
sha256sums=('31f8a0ff81031b2f0b77f107c7cb097ddf4c6d311c21482433d11c6ae01c3257')

prepare() {
	cd "$pkgname-$pkgver"

	cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
	cd "$pkgname-$pkgver"

	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	export CARGO_PROFILE_RELEASE_LTO=false

	cargo build --frozen --release --all-features
}

package() {
	cd "$pkgname-$pkgver"

	install -Dm755 "target/release/ripen" -t "$pkgdir/usr/bin/"
	install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
	install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
