# Maintainer: Benjamin Abendroth <braph93@gmx.de>

pkgname=nbfc-gtk
pkgver=1.0.0
pkgrel=1
pkgdesc="Graphical User Interface (GUI) for NBFC-Linux (Gtk-based)"
arch=('any')
url="https://github.com/nbfc-linux/nbfc-gtk"
makedepends=('python3')
depends=('nbfc-linux>=0.4.0' 'python-gobject' 'gtk4' 'polkit')
license=('GPL-3.0-only')
source=("https://github.com/nbfc-linux/${pkgname}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('dadbce8e35c9084974ae30be7806229949265845e9ca177661d5a8043765c7ea')

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  make
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  make DESTDIR="${pkgdir}" install
}

# vim:set ts=2 sw=2 et:
