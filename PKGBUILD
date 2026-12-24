# Maintainer: Caleb Maclennan <caleb@alerque.com>

_pkgname=EstiSketch
pkgname=${_pkgname,,}
pkgver=1.2.0
pkgrel=1
pkgdesc='2D/30 architectural drafting and construction estimation tool'
arch=(x86_64)
url="https://github.com/andyswings/$_pkgname"
license=(MIT)
depends=(pango
         python
         python-cairo
         python-gobject
         python-numpy)
makedepends=(cargo
             git
             python-{build,installer,wheel}
             python-setuptools)
_archive="$_pkgname-$pkgver"
source=("$url/archive/$pkgver/$_archive.tar.gz")
sha256sums=('3a002433f5911df49ee3b5a7c302541076d308ecd2f787cb4cf967334a0f7918')

_srcenv() {
	cd "$_archive"
	export CARGO_HOME="$srcdir"
	if check_option debug y; then
		export CARGO_PROFILE_RELEASE_DEBUG=2
		export CARGO_PROFILE_RELEASE_STRIP=false
	fi
	if check_option lto y; then
		export CARGO_PROFILE_RELEASE_LTO=thin
		export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=1
	fi
	export CARGO_PROFILE_RELEASE_OPT_LEVEL=3
	CFLAGS+=' -fno-lto'
	export CARGO_TARGET_DIR=target
	export RUSTUP_TOOLCHAIN=stable
}

prepare() {
	_srcenv
	pushd rust
	cargo fetch --target host-tuple
}

build() {
	_srcenv
	python -m build -wn
}

package() {
	cd "$_archive"
	python -m installer -d "$pkgdir" dist/*.whl
	install -Dm0644 -t "$pkgdir/usr/share/licenses/$pkgname/" LICENSE.txt
}
