# Maintainer: Trumpetrespas <milesward2004 [at] gmail [dot] com>
pkgname=dvdoc
_name="${pkgname}s"
pkgver=0.4.0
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
	'brotli'
	'httrack'
)
makedepends=('cargo' 'clang')
source=("$_name-$pkgver.tar.gz::https://github.com/mward25/$_name/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('a17694dbd2d832787491e95257a31f0443b44f4bc8e5f3886fadd8c7b8541270')
_src_env() {
	export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
	export ZSTD_SYS_USE_PKG_CONFIG=1
	export ZSTD_SYS_USE_PKG_CONFIG=1
	export HTTRACK_SYS_SKIP_BUILD=1
}

prepare() {
	_src_env
	cd "$_name-$pkgver"
	export RUSTUP_TOOLCHAIN=stable

	cargo fetch --locked --target host-tuple
}
build() {
	_src_env
	cd "$_name-$pkgver"
	export RUSTUP_TOOLCHAIN=stable
	unset CFLAGS CXXFLAGS LDFLAGS
	cargo build --release --offline --manifest-path ./Cargo.toml
}

package() {
	_src_env
	cd "$_name-$pkgver"
	install -vDm 755 "target/release/dvdoc" "$pkgdir/usr/bin/dvdoc"
}
