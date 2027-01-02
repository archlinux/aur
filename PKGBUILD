_pkgname=nagi
pkgname=nagi-git
pkgver=0.1.8.r0.7b8fd28
pkgrel=1
pkgdesc='a small, focused wayland compositor inspired by niri'
arch=('x86_64' 'aarch64')
url="https://github.com/rtgiskard/${_pkgname}"
license=('GPL-3.0-or-later')
depends=('libdrm' 'libinput' 'libxkbcommon' 'mesa' 'seatd' 'systemd-libs' 'wayland')
makedepends=('git' 'rust' 'clang' 'pkgconf')
optdepends=(
	'xwayland-satellite: X11 application support'
	'xorg-xwayland: Xwayland server for xwayland-satellite'
	'xdg-desktop-portal: desktop integration'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source=("git+https://github.com/rtgiskard/${_pkgname}.git")
b2sums=('SKIP')

pkgver() {
	git -C "${_pkgname}" describe --long --tags --always | sed 's/^v//;s/\([^-]*-\)g/r\1/;s/-/./g'
}

prepare() {
	cd "${_pkgname}"
	cargo fetch --locked
}

build() {
	cd "${_pkgname}"
	export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=${srcdir}=/dbg"
	NAGI_GIT_VERSION="$pkgver" cargo build --frozen --release --target-dir .cache/target
}

package() {
	cd "${_pkgname}"
	make install-only PREFIX=/usr DESTDIR="$pkgdir" CARGO_TARGET_DIR=.cache/target
}
