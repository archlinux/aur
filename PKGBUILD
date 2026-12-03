# Maintainer: Andreas Baumann <mail@andreasbaumann.cc>

pkgname=lundukevideo
pkgver=1.1.0
pkgrel=2
# upstream tags a Debian-style packaging revision on top of the 1.1.0 release
_rev=12
pkgdesc="Simple GTK3 video and audio player for the Lunduke Computer Operating System (LCOS)"
arch=('x86_64')
url="https://github.com/BryanLunduke/LundukeVideo"
license=('GPL-3.0-or-later')
depends=('gtkmm3' 'gtk3' 'glibmm' 'glib2' 'mpv' 'libepoxy' 'libx11' 'librsvg')
makedepends=('meson' 'ninja')
source=("$pkgname-$pkgver-$_rev.tar.gz::$url/archive/refs/tags/v$pkgver-$_rev.tar.gz")
sha256sums=('a445ead064205ae309fdb512d725df62a05a4b4b9979c03e38781270db12180a')

build() {
	arch-meson "LundukeVideo-$pkgver-$_rev" build
	meson compile -C build
}

package() {
	meson install -C build --destdir "$pkgdir"
}
