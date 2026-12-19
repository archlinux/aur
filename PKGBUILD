# Maintainer: Ciro Sanchez <cirodario37@gmail.com>
pkgname='sysex-controls'
pkgver=0.2.29
pkgrel=3
arch=('x86_64')
pkgdesc="Linux alternative to the MIDI Control Center software"
url="https://codeberg.org/soyer/sysex-controls"
license=('GPL-3.0-only')
depends=('gtk4' 'libadwaita' 'alsa-lib' 'hicolor-icon-theme')
makedepends=('meson' 'gcc' 'git' 'ninja')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
sha256sums=('40f6ecda5aceaa02cb419d96b4dd682f141c54e12c3ffbb8da57e300f0190605')

build() {
    cd "${pkgname}"
    arch-meson builddir
    meson compile -C builddir
}

package() {
    cd "${pkgname}"
    DESTDIR="$pkgdir" meson install -C builddir
}
