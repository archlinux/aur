# Maintainer: ARKye03 <rafa03-dev@proton.me>

pkgname=uwsm-rs-git
_pkgname=uwsm-rs
pkgver=r52.18a4a95
pkgrel=1
pkgdesc="Universal Wayland Session Manager, native Rust port"
arch=('x86_64')
url="https://github.com/ARKye03/uwsm-rs"
license=('MIT')
depends=('glibc' 'gcc-libs' 'systemd' 'util-linux')
makedepends=('git' 'cargo' 'scdoc')
optdepends=(
	'libnewt: whiptail dialogs'
	'libnotify: desktop notifications'
	'fuzzel: uuctl menu'
	'bemenu: uuctl menu'
	'wofi: uuctl menu'
	'tofi: uuctl menu'
)
provides=('uwsm')
conflicts=('uwsm')
source=("git+$url")
sha256sums=('SKIP')

pkgver() {
	cd "$_pkgname" || exit
	printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
	cd "$_pkgname" || exit
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target "$(rustc -vV | sed -n 's|host: ||p')"
}

build() {
	cd "$_pkgname" || exit
	export RUSTUP_TOOLCHAIN=stable CARGO_NET_OFFLINE=true
	# xtask builds the binary with install paths baked in, so stage here and copy in package()
	cargo xtask install --prefix /usr --destdir "$srcdir/stage" --uuctl --fumon --uwsm-app
}

package() {
	cp -a "$srcdir/stage/." "$pkgdir/"
}
