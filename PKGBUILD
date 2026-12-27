# Maintainer: hyperpuncher
pkgname=voxl
pkgver=0.4.1
pkgrel=1
pkgdesc='Low-latency X11 desktop streaming for the browser (H.264 over WebSocket)'
arch=('x86_64' 'aarch64')
url='https://github.com/tembo/voxl'
license=('MIT' 'OFL-1.1')
depends=('glibc' 'libgcc' 'libpulse' 'libyuv' 'opus' 'x264')
makedepends=('cargo' 'clang' 'esbuild')
optdepends=('xorg-server-xvfb: headless X11 virtual framebuffer for zero-copy capture')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('e9b41fceee2d67b0c8148659adc01fd2bfeaba956e7d96d074d1eae474960406')

prepare() {
	cd "${srcdir}/${pkgname}-${pkgver}"
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
	cd "${srcdir}/${pkgname}-${pkgver}"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	cargo build --frozen --release
}

check() {
	cd "${srcdir}/${pkgname}-${pkgver}"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	cargo test --frozen --release
}

package() {
	cd "${srcdir}/${pkgname}-${pkgver}"
	install -Dm755 target/release/voxl "${pkgdir}/usr/bin/voxl"
	install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" LICENSE web/inter-LICENSE.txt
}
