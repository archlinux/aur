# Maintainer: Absolucy <lucy@absolucy.moe>
pkgname=rapid-mapping-device
_srcname=rmd
pkgver=1.14.0
pkgrel=1
pkgdesc="Rapid Mapping Device: a map editor for Space Station 13"
arch=('x86_64')
url="https://github.com/exdal/rmd"
license=('MIT')
depends=(
	'gcc-libs'
	'glibc'
	'libx11'
	'libxcb'
	'libxcursor'
	'libxi'
	'libxkbcommon'
	'libxrandr'
	'vulkan-icd-loader'
	'wayland'
	'zenity'
)
makedepends=('cargo' 'git')
optdepends=('vulkan-driver: Vulkan rendering')
options=('!lto')
source=(
	"$_srcname::git+$url.git#tag=v$pkgver"
	"$pkgname.desktop"
)
sha256sums=('a36b2bbf7d2ddceffd602fc38b52ea07ec94b596d46f98c101f5cb9bc0f81e7c'
            '6797a0baaa890502f739345dcc1249b2df9859459dc0fc987c46d2d89b6b8cc2')

prepare() {
	cd "$_srcname"
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
	cd "$_srcname"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	cargo build --frozen --release --package editor --bin rmde
	cargo build --frozen --release --package net --bin rmds
}

package() {
	cd "$_srcname"
	install -Dm755 target/release/rmde "$pkgdir/usr/bin/rmde"
	install -Dm755 target/release/rmds "$pkgdir/usr/bin/rmds"
	install -Dm644 rmd/editor/assets/icon.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/$pkgname.png"
	install -Dm644 "$srcdir/$pkgname.desktop" "$pkgdir/usr/share/applications/$pkgname.desktop"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
