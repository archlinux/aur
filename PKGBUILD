# Maintainer: Trumpetrespas <milesward2004 [at] gmail [dot] com>
pkgname=dvdoc
_name="${pkgname}s"
pkgver=0.2.0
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
sha256sums=('2958daa00bae03c266419b965a452f7122942206a98a149c566719502a5ca2fa')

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
