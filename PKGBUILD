# Maintainer: hyperpuncher
pkgname=cargo-fframes-git
pkgver=1.4.2.r2.g779928a
pkgrel=1
pkgdesc='Project generator for the fframes video rendering framework'
arch=('x86_64' 'aarch64')
url='https://github.com/dmtrKovalenko/fframes'
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('cargo' 'git')
optdepends=(
	'cargo: build and render generated fframes projects'
	'ffmpeg: ffprobe and media tooling'
	'x264: H.264 video encoding'
	'x265: H.265 video encoding'
	'opus: Opus audio encoding'
	'nasm: x86 assembly for building FFmpeg from source'
	'yasm: x86 assembly for building FFmpeg from source'
	'ninja: building Skia from source'
	'clang: bindgen for FFmpeg and Skia bindings'
	'vulkan-icd-loader: Skia Vulkan GPU rendering and native preview'
)
provides=("cargo-fframes=${pkgver}")
conflicts=('cargo-fframes')
options=('!lto')
source=("fframes::git+${url}.git#branch=main")
sha256sums=('SKIP')

pkgver() {
	cd "${srcdir}/fframes"
	git describe --tags --long --match 'v[0-9]*' --abbrev=7 | sed 's/^v//;s/-/.r/;s/-/./g'
}

prepare() {
	cd "${srcdir}/fframes"
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
	cd "${srcdir}/fframes"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	cargo build --frozen --release -p cargo-fframes
}

check() {
	cd "${srcdir}/fframes"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	cargo test --frozen -p cargo-fframes
}

package() {
	cd "${srcdir}/fframes"
	install -Dm755 target/release/cargo-fframes "${pkgdir}/usr/bin/cargo-fframes"
	install -Dm644 LICENSE.txt "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
