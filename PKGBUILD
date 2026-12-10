# Maintainer: Soham Sinha <sinha.soham@outlook.com>
pkgname=wl-paper-git
_pkgname=wl-paper
pkgver=r31.379477a
pkgrel=1
pkgdesc="Live Wallpapers for Wayland compositors supporting wlr-layer-shell, using libvlc."
arch=(x86_64)
url="https://github.com/Game-Glide/wl-paper"
license=('GPL-2.0-only')
depends=(glibc wayland libglvnd libvlc vlc-plugins-base vlc-plugin-ffmpeg)
makedepends=(git)
optdepends=('vlc-plugin-pulse: PulseAudio output')
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
	cd "${_pkgname}"
	printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
	cd "${_pkgname}"
	make
}

package() {
	cd "${_pkgname}"
	install -Dm755 build/out/wl-paper "$pkgdir/usr/bin/wl-paper"
}
