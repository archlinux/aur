# Maintainer: ARKye03 <rafa03-dev@proton.me>

pkgname=gbtracker-git
_pkgname=gbtracker
pkgver=r55.ccfe504
pkgrel=1
pkgdesc="Desktop tracker for git-bug issues across repositories"
arch=('x86_64')
url="https://github.com/ARKye03/gbtracker"
license=('MIT')
depends=(
	'gcc-libs'
	'glibc'
	'vulkan-icd-loader'
	'wayland'
	'libxkbcommon'
	'libxkbcommon-x11'
	'libx11'
	'libxcursor'
	'libxi'
	'hicolor-icon-theme'
	'git'
	'git-bug'
)
makedepends=('cargo' 'git')
optdepends=('xdg-desktop-portal: folder picker')
provides=('gbtracker')
conflicts=('gbtracker')
# rust-lld can't read GCC LTO objects from wayland-backend's C shim
options=('!lto' '!debug')
source=("git+$url")
sha256sums=('SKIP')

pkgver() {
	cd "$_pkgname"
	printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
	export RUSTUP_TOOLCHAIN=stable
	cd "$_pkgname"
	cargo fetch --locked --target "$(rustc -vV | sed -n 's|host: ||p')"
}

build() {
	export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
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
	install -Dm755 target/release/gbtracker "$pkgdir/usr/bin/gbtracker"
	install -Dm644 packaging/arch/gbtracker.desktop "$pkgdir/usr/share/applications/gbtracker.desktop"
	install -Dm644 assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/gbtracker.svg"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
