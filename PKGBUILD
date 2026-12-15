# Maintainer: Velocifyer <velocifyer at] velocifyer.com> (obfuscated)
pkgname=mosh-rs
pkgver=0.1.5
pkgrel=3
provides=('mosh')
pkgdesc='A rust based reimplementation of mosh with scrollback support'
url="https://github.com/Arunjay4213/mosh-rs"
source=("mosh-rs-${pkgver}-3.tar.gz::https://github.com/Arunjay4213/mosh-rs/releases/download/v${pkgver}/mosh-rs-${pkgver}-source.tar.gz"
		"mosh-rs-${pkgver}.tar.gz.signature::https://github.com/Arunjay4213/mosh-rs/releases/download/v${pkgver}/mosh-rs-${pkgver}-source.tar.gz.v6.sig"
		"mosh-rs-v6.KEY")
arch=('x86_64') # Other architectures probably work
license=('GPL-3.0-or-later')
makedepends=('cargo' 'rsop')
b2sums=('5f80b93c4b13423dd45e0058ff0969711bcc4ca2db154097749f708e36bc73e7e2679c7efd452050a4f2dc2bc1cf8e12511b36db7716aa91f68283d0664b009b'
        '7924e47beed90caaa3ffe0d5097df45674a779bb7e4483cedb8c28187e6bbfa92aa912a168a08caa8335aa0925a7f82d1977e7f38a37a37a1cc89d1a276b74a0'
        '91ae8b30e25e98ed35aa06aca9fbc228e52965cdb3145c7af8e0754c9165701c43bf8d0b83dcb41d5867050241b875310ed1b2e4070c3320c80efcf1ad075a10')
conflicts=('mosh')
optdepends=('openssh: Use SSH to bootstrap a connection')
depends=('gcc-libs' 'glibc')

verify () {
	rsop verify \
		"${SRCDEST:-.}/mosh-rs-${pkgver}.tar.gz.signature" \
		mosh-rs-v6.KEY \
		< "${SRCDEST:-.}/mosh-rs-${pkgver}-3.tar.gz"
}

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
