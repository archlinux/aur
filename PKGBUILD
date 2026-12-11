# Maintainer: Trumpetrespas <milesward2004 [at] gmail [dot] com>
pkgname=dvdoc
_name="${pkgname}s"
pkgver=0.1.2
pkgrel=1
pkgdesc="A simple cli documentation program that utilizes the documentation you already have"
arch=('x86_64' 'aarch64')
url="https://github.com/mward25/$_name"
license=('GPL-3.0-or-later')
groups=()
depends=(
	'glibc'
	'libgcc'
	'libcrypto-awslc'
	'sqlite'
	'zstd'
)
makedepends=('cargo')
source=("$_name-$pkgver.tar.gz::https://github.com/mward25/$_name/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('1f0891418859d752161cbc2e815f1abfa787faa4c6c564d33a80780a57a9df22')

export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
export ZSTD_SYS_USE_PKG_CONFIG=1

prepare() {
	cd "$_name-$pkgver"
	export RUSTUP_TOOLCHAIN=stable

	cargo fetch --locked --target host-tuple
}
build() {
	cd "$_name-$pkgver"
	export RUSTUP_TOOLCHAIN=stable
	unset CFLAGS CXXFLAGS LDFLAGS
	cargo build --release --offline --manifest-path ./Cargo.toml
}

package() {
	cd "$_name-$pkgver"
	install -vDm 755 "target/release/dvdoc" "$pkgdir/usr/bin/dvdoc"
}
