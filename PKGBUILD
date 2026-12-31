# Maintainer: Nomadcxx <noovie@gmail.com>
pkgname=scenefx-sysc
_tag=0.5-sysc2
pkgver=0.5.sysc2
pkgrel=1
pkgdesc="SceneFX 0.5 with HDR, window effects and fractional scaling, for sysc-compositor"
url="https://github.com/Nomadcxx/scenefx"
arch=('x86_64')
license=('MIT')
depends=('glibc' 'lcms2' 'libdrm' 'libglvnd' 'libxkbcommon' 'mesa' 'pixman' 'wayland' 'wlroots0.20')
makedepends=('glslang' 'meson' 'wayland-protocols')
provides=('scenefx=0.5' 'libscenefx-0.5.so')
conflicts=('scenefx')
install=scenefx-sysc.install
source=("scenefx-${_tag}.tar.gz::${url}/archive/refs/tags/${_tag}.tar.gz")
sha256sums=('31eff31760a68a122cab0fc06b17367447b9a555104e05589d6ac87403cd6c55')

build() {
	arch-meson "scenefx-${_tag}" build
	meson compile -C build
}

check() {
	meson test -C build --print-errorlogs
}

package() {
	meson install -C build --destdir "${pkgdir}"
	install -Dm 644 "scenefx-${_tag}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
