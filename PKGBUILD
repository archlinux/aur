# Maintainer: Benjamin Abendroth <braph93@gmx.de>

pkgname=nbfc-tray
pkgver=1.1.0
pkgrel=1
pkgdesc="Generic System Tray Applet for NBFC-Linux"
arch=('i686' 'x86_64')
url="https://github.com/nbfc-linux/nbfc-tray"
license=('GPL-3.0-only')
makedepends=('meson' 'gtk3')
depends=('gtk3')
source=("$pkgname-$pkgver.tar.gz::https://github.com/nbfc-linux/nbfc-tray/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('53462764700bf3ec1aaf512232deab7ab64324e06a29275029774c64f42abcea')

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
