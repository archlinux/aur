# Maintainer: Benjamin Abendroth <braph93@gmx.de>

pkgname=nbfc-tray
pkgver=0.1.0
pkgrel=1
pkgdesc="Generic System Tray Applet for NBFC-Linux"
arch=('i686' 'x86_64')
url="https://github.com/nbfc-linux/nbfc-tray"
license=('GPL-3.0-only')
makedepends=('meson' 'gtk3')
depends=('gtk3')
source=("$pkgname-$pkgver.tar.gz::https://github.com/nbfc-linux/nbfc-tray/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('13e486893a133da655a97eea5a5f7eb839d560a200ce0c8a6410971098eb5560')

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
