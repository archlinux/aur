# Maintainer: jackssrt <jack at jackssrt dot com>
pkgname="slim-osc"
pkgver=1.0.1
pkgrel=1
epoch=
pkgdesc="incredibly thin program for displaying pc stats in a vrchat message."
arch=("x86_64")
url="https://github.com/jackssrt/slim-osc"
license=("MIT OR Apache-2.0")
depends=()
makedepends=(cargo)
checkdepends=()
optdepends=()

source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=("ef0b7c8fb478f27d7454ef15ba0751e3c5a5ee814c06ddac135c66e20e0a663d")

build() {
	cd "$srcdir/$pkgname-$pkgver"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	cargo build --frozen --release --all-features
}

package() {
	cd "$srcdir/$pkgname-$pkgver"
	install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/slim-osc"
	install -Dm644 LICENSE-MIT "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
	install -Dm644 LICENSE-APACHE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
