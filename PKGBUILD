# Maintainer: Benjamin Abendroth <braph93@gmx.de>

pkgname=nbfc-tray
pkgver=1.0.0
pkgrel=1
pkgdesc="Generic System Tray Applet for NBFC-Linux"
arch=('i686' 'x86_64')
url="https://github.com/nbfc-linux/nbfc-tray"
license=('GPL-3.0-only')
makedepends=('meson' 'gtk3')
depends=('gtk3')
source=("$pkgname-$pkgver.tar.gz::https://github.com/nbfc-linux/nbfc-tray/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('5aa078622447b9d8f6e447615e82612fbabdcc55d1320f33410f41dae2c354ba')

build() {
	cd "${srcdir}/${pkgname}-${pkgver}"

  meson setup build --prefix=/usr
  meson compile -C build
}

package() {
	cd "${srcdir}/${pkgname}-${pkgver}"

  DESTDIR="$pkgdir" meson install -C build
}

# vim:set ts=2 sw=2 et:
