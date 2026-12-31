# Maintainer: HurricanePootis <hurricanepootis@protonmail.com>
pkgname=chiikawa-cli
pkgver=r2.04890d1
pkgrel=1
pkgdesc="Rust CLI to print an ASCII Chiikawa"
arch=('x86_64')
url="https://github.com/ekusiadadus/chiikawa-cli/"
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('cargo' 'git')
source=("git+$url#commit=04890d14fae7f82c8a5d43e813469aaf41957335")
sha256sums=('a5dc762287a6f9e0d75a283097c500002cad5017bc6b2f11e550850a47e5014d')

prepare() {
	cd "$srcdir/$pkgname"
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target host-tuple
}

build() {
	cd "$srcdir/${pkgname}"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	cargo build --frozen --release --all-features
}

package() {
	cd "$srcdir/${pkgname}"
	install -Dm755 target/release/${pkgname::-4} "${pkgdir}/usr/bin/chiikawa"
}
