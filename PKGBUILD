# Maintainer: Benjamin Abendroth <braph93@gmx.de>

pkgname=nbfc-xfce4-tray
pkgver=0.2.0
pkgrel=1
pkgdesc="XFCE4 Panel Plugin for NBFC-Linux"
arch=('i686' 'x86_64')
url="https://github.com/nbfc-linux/nbfc-xfce4-tray"
license=('GPL-3.0-only')
makedepends=('meson' 'xfce4-panel')
depends=('xfce4-panel')
source=("$pkgname-$pkgver.tar.gz::https://github.com/nbfc-linux/nbfc-xfce4-tray/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('c8e379cba3a5db6dee8e6f6f36618ad4bf4080113c8a3fe9e14ca0a3c3398526')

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
