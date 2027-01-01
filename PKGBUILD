# Contributor: Balló György <ballogyor+arch at gmail dot com>

pkgname=easyflatpak
pkgver=4.12.5
pkgrel=1
pkgdesc='Manage your flatpaks with a simple GUI'
arch=(any)
url='https://github.com/imikado/dupotEasyFlatpak'
license=(LGPL-2.1-only)
depends=(
  bash
  flatpak
  gdk-pixbuf2
  glib2
  graphene
  gtk4
  hicolor-icon-theme
  libadwaita
  pango
  python
  python-gobject
)
makedepends=(git)
source=("git+https://github.com/imikado/dupotEasyFlatpak.git#tag=$pkgver")
b2sums=(1363521d7214ca11c1dcfb062e72ccc5455a175ead552593a39817829d629cc4027e467261783cc9c921a7420440ba1c60ec120992029282db39869529f3bc6f)

prepare() {
  cd dupotEasyFlatpak
  sed -i 's|$(LIBDIR)/main.py|$(PREFIX)/share/dupot-easy-flatpak/main.py|' Makefile
}

package() {
  cd dupotEasyFlatpak
  make DESTDIR="$pkgdir" PREFIX=/usr install

  python -m compileall -d /usr/share "$pkgdir/usr/share"
  python -O -m compileall -d /usr/share "$pkgdir/usr/share"
}
