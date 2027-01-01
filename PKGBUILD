# Maintainer: Caleb Maclennan <caleb@alerque.com>

pkgname=isocast
pkgver=0.0.19
pkgrel=1
url="https://$pkgname.xyz"
_url="https://github.com/R44VC0RP/$pkgname"
pkgdesc='OBS alternative that records every source as its own file'
arch=(x86_64)
license=(MIT Apache-2.0)
depends=(alsa-lib
         fontconfig
         freetype2
         glibc # libc.so libm.so
         gst-libav
         gst-plugins-base
         gst-plugins-base-libs
         gst-plugins-good
         gstreamer
         gtk4
         libgcc
         libglvnd
         libpipewire
         libx11
         libxcursor
         libxi
         libxkbcommon
         libxkbcommon-x11
         libxrandr
         openh264
         openssl
         vulkan-driver
         vulkan-icd-loader
         wayland
         webkitgtk-6.0)
makedepends=(cargo
             clang
             cmake
             nasm
     ninja)
_archive="$pkgname-$pkgver"
source=("$_url/archive/refs/tags/v$pkgver/$_archive.tar.gz")
sha256sums=('c814e65d63ed1f930e76923683fae71c126c800f8bc62ac77791552dc2a4b12e')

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
	export CARGO_TARGET_DIR=target
	export RUSTUP_TOOLCHAIN=stable
	CFLAGS+=' -ffat-lto-objects'
	CPPFLAGS+=' -ffat-lto-objects'
}

prepare() {
	_srcenv
	cargo fetch --locked --target host-tuple
}

build() {
	_srcenv
	cargo build --frozen --release
}

package() {
	depends+=(libasound.so
	          libgcc_s.so)
	cd "$_archive"
	install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/$pkgname"{,d,-rune,-vst2}
	install -Dm0644 -t "$pkgdir/usr/share/licenses/$pkgname/" LICENSE-{APACHE,MIT}
}
