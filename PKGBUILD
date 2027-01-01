# Maintainer: ARKye03 <rafa03-dev@proton.me>

pkgname=aella-git
_pkgname=aella
pkgver=r53.b943397
pkgrel=1
pkgdesc="Offline English grammar checker, desktop app and CLI"
arch=('x86_64')
url="https://github.com/ARKye03/aella"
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
)
makedepends=('cargo' 'git')
provides=('aella')
conflicts=('aella')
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
	cargo build --frozen --release -p aella-desktop -p aella-cli
}

check() {
	export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
	cd "$_pkgname"
	cargo test --frozen --release --workspace
}

package() {
	cd "$_pkgname"
	install -Dm755 target/release/aella-desktop "$pkgdir/usr/bin/aella-desktop"
	install -Dm755 target/release/aella-cli "$pkgdir/usr/bin/aella"
	install -Dm644 packaging/arch/aella.desktop "$pkgdir/usr/share/applications/aella.desktop"
	install -Dm644 aella-desktop/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/aella.svg"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
