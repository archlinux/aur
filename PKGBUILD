# Maintainer: ARKye03 <rafa03-dev@proton.me>

pkgname=pick_def_app-git
_pkgname=pick_def_app
pkgver=0.2.0.r3.g359d393
pkgrel=1
pkgdesc="Pick which application opens each file type"
arch=('x86_64')
url="https://github.com/ARKye03/pick_def_app"
license=('MIT')
depends=(
	'gcc-libs'
	'glibc'
	'vulkan-icd-loader'
	'wayland'
	'libxkbcommon'
	'libxkbcommon-x11'
	'libx11'
	'libxcb'
	'fontconfig'
	'freetype2'
)
makedepends=('cargo' 'git')
provides=('pick_def_app')
conflicts=('pick_def_app')
# rust-lld can't read GCC LTO objects from wayland-backend's C shim
options=('!lto' '!debug')
source=("git+$url")
sha256sums=('SKIP')

pkgver() {
	cd "$_pkgname"
	git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
	export RUSTUP_TOOLCHAIN=stable
	cd "$_pkgname"
	cargo fetch --locked --target "$(rustc -vV | sed -n 's|host: ||p')"
}

build() {
	export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target CARGO_PROFILE_RELEASE_LTO=thin
	cd "$_pkgname"
	cargo build --frozen --release
}

check() {
	export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
	cd "$_pkgname"
	cargo test --frozen --release
}

package() {
	cd "$_pkgname"
	install -Dm755 "target/release/$_pkgname" -t "$pkgdir/usr/bin/"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 "$_pkgname.png.in" "$pkgdir/usr/share/pixmaps/$_pkgname.png"
	install -Dm644 "$_pkgname.desktop.in" "$pkgdir/usr/share/applications/$_pkgname.desktop"
}
