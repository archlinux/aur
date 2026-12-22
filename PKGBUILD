# Maintainer: Benjamin Abendroth <braph93@gmx.de>

pkgname=nbfc-gtk
pkgver=1.1.0
pkgrel=1
pkgdesc="Graphical User Interface (GUI) for NBFC-Linux (Gtk-based)"
arch=('any')
url="https://github.com/nbfc-linux/nbfc-gtk"
makedepends=('python3')
# fix(namcap E:missing dependencies): python (stdlib), hicolor-icon-theme
# (icon theme hierarchy), glib2 (Gio/GLib/GObject typelibs) are runtime deps.
depends=('nbfc-linux>=0.4.0' 'python' 'python-gobject' 'gtk4' 'polkit' 'hicolor-icon-theme' 'glib2')
license=('GPL-3.0-or-later')
source=("$pkgname-$pkgver.tar.gz::https://github.com/nbfc-linux/${pkgname}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('0875846e1e897f47bbbf644c7a21c947993b4c8c2c133f9fd1b582bac70fc56d')

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  make
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  make DESTDIR="${pkgdir}" install
}

# vim:set ts=2 sw=2 et:
