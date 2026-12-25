# Maintainer: Agil Mammadov <mammadovagil@proton.me>
pkgname=ripencli
pkgver=2.1.3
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
sha256sums=('66b7cc71213b26a11705393823648b3aeea4ee77bc5774cc01de247398685074')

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
