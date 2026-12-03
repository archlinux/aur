# Maintainer: Andreas Baumann <mail@andreasbaumann.cc>

pkgname=lunduke-paint
pkgver=1.1.0
pkgrel=1
# upstream tags a Debian-style packaging revision on top of the release
_rev=2
pkgdesc="Traditional Linux X11 paint program (GTK3/gtkmm), classic MS Paint + KolourPaint feel"
arch=('x86_64')
url="https://github.com/BryanLunduke/lunduke-paint"
license=('GPL-3.0-or-later')
depends=('gtkmm3' 'cairomm' 'gdk-pixbuf2' 'glib2' 'libarchive' 'pugixml' 'zlib' 'pango')
makedepends=('meson' 'ninja')
source=("$pkgname-$pkgver-$_rev.tar.gz::$url/archive/refs/tags/v$pkgver-$_rev.tar.gz")
sha256sums=('6bba62fe4233903807cc4a1f0d0a5cbb75454840facd3b9cd16d9c287a0af0c3')

build() {
	arch-meson "$pkgname-$pkgver-$_rev" build
	meson compile -C build
}

check() {
	# ora: upstream's own GIF fixture is rejected by current gdk-pixbuf
	meson test -C build --print-errorlogs --exclude ora
}

package() {
	meson install -C build --destdir "$pkgdir"
}
