# Maintainer: Benjamin Abendroth <braph93@gmx.de>

pkgname=nbfc-tray
pkgver=1.2.0
pkgrel=1
pkgdesc="Generic System Tray Applet for NBFC-Linux"
arch=('i686' 'x86_64')
url="https://github.com/nbfc-linux/nbfc-tray"
license=('GPL-3.0-or-later')
makedepends=('meson' 'gtk3')
# fix: namcap E: "Dependency glib2/glibc detected and not included" -- the
# binary links libc.so.6 and the glib/gobject/gio libraries directly, so they
# must be declared as runtime dependencies.
depends=('gtk3' 'glib2' 'glibc')
source=("$pkgname-$pkgver.tar.gz::https://github.com/nbfc-linux/nbfc-tray/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('882f64ee53486b9b6547551868bde4145c9884c10d79fb83b3832f9edb68ebc6')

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
