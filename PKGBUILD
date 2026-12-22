# Maintainer: Benjamin Abendroth <braph93@gmx.de>

pkgname=nbfc-xfce4-tray
pkgver=1.1.0
pkgrel=1
pkgdesc="XFCE4 Panel Plugin for NBFC-Linux"
arch=('i686' 'x86_64')
url="https://github.com/nbfc-linux/nbfc-xfce4-tray"
license=('GPL-3.0-or-later')
makedepends=('meson' 'xfce4-panel')
# fix: namcap E: "Dependency glib2/glibc detected and not included" -- the
# plugin links libgtk-3/libgdk-3/libgdk_pixbuf (gtk3, gdk-pixbuf2),
# libglib/libgobject (glib2) and libc (glibc) directly, so declare them,
# not just xfce4-panel.
depends=('xfce4-panel' 'gtk3' 'gdk-pixbuf2' 'glib2' 'glibc')
source=("$pkgname-$pkgver.tar.gz::https://github.com/nbfc-linux/nbfc-xfce4-tray/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('34a8d83e7c38061bad727a0dc049a6f179b57cb7a7239517e391f096091c0e1b')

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
