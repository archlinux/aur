# Maintainer: Velocifyer <velocifyer at] velocifyer.com> (obfuscated)
pkgname=mosh-rs
pkgver=0.1.5
pkgrel=1
provides=('mosh')
pkgdesc='A rust based reimplementation of mosh with scrollback support'
url="https://github.com/Arunjay4213/mosh-rs"
source=("mosh-rs-${pkgver}.tar.gz::https://github.com/Arunjay4213/mosh-rs/archive/refs/tags/v${pkgver}.tar.gz")
arch=('x86_64' 'aarch64')
license=('GPL-3.0-or-later')
makedepends=('cargo')
b2sums=('0f5995cfa3ffbd136b0fa6dce8dbfd23d705b3627e4cab1d1ef652b3554f26246fe098fb63fbc01ba9998ed1e761783162fe85ff10115f98419ea09887e0dc4e')
conflicts=('mosh')
optdepends=('openssh: Use SSH to bootstrap a connection')
depends=('gcc-libs' 'glibc')

prepare () {
	cd "$srcdir/mosh-rs-$pkgver"
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target host-tuple
}

build () {
	cd "$srcdir/mosh-rs-$pkgver"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	cargo build --frozen --release --all-features --workspace
}

package() {
	cd "$srcdir/mosh-rs-$pkgver"
	install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/mosh"
	install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/mosh-server"
	install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/mosh-client"
	install -Dm0644 -t "$pkgdir/usr/share/doc/mosh-rs" "README.md"
	install -Dm0644 -t "$pkgdir/usr/share/licenses/mosh-rs" "LICENSE"
	install -Dm0644 -t "$pkgdir/usr/share/man/man1" "man/mosh.1"
	install -Dm0644 -t "$pkgdir/usr/share/man/man1" "man/mosh-client.1"
	install -Dm0644 -t "$pkgdir/usr/share/man/man1" "man/mosh-server.1"
	install -Dm0644 -t "$pkgdir/usr/share/bash-completion/completions" "conf/bash-completion/completions/mosh"
}
