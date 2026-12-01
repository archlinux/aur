# Maintainer: Aethar <elliott.ashby88@gmail.com>

pkgname=roke
pkgver=0.5.1
pkgrel=1
pkgdesc="Terminal todo and kanban app with vim keybindings and mouse support"
arch=('x86_64' 'aarch64')
url="https://github.com/Aethar01/roke"
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc')
makedepends=('cargo')
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('1b7498b9dbd8bda61616cdf3ab21f687c845656ef3053487f44af43a0ebfc035')

prepare() {
	cd "$pkgname-$pkgver"
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
	cd "$pkgname-$pkgver"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	cargo build --frozen --release
}

check() {
	cd "$pkgname-$pkgver"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	cargo test --frozen
}

package() {
	cd "$pkgname-$pkgver"
	install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
	install -Dm644 LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
	install -Dm644 LICENSE-APACHE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
	install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"

	install -dm755 \
		"$pkgdir/usr/share/bash-completion/completions" \
		"$pkgdir/usr/share/zsh/site-functions" \
		"$pkgdir/usr/share/fish/vendor_completions.d"
	"target/release/$pkgname" completions bash > "$pkgdir/usr/share/bash-completion/completions/$pkgname"
	"target/release/$pkgname" completions zsh > "$pkgdir/usr/share/zsh/site-functions/_$pkgname"
	"target/release/$pkgname" completions fish > "$pkgdir/usr/share/fish/vendor_completions.d/$pkgname.fish"
}
