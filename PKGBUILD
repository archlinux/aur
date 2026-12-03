# Maintainer: Andreas Baumann <mail@andreasbaumann.cc>

pkgname=lundukecity2
pkgver=2.0.0
pkgrel=2
# upstream tags a Debian-style packaging revision on top of the 2.0.0 release
_rev=1
pkgdesc="SDL3 city-builder for the Lunduke Computer Operating System (LCOS), successor to Lunduke City"
arch=('x86_64')
url="https://github.com/BryanLunduke/lundukecity2"
license=('GPL-3.0-or-later')
depends=('sdl3' 'cairo' 'pango' 'fontconfig')
makedepends=('meson' 'ninja')
source=("$pkgname-$pkgver-$_rev.tar.gz::$url/archive/refs/tags/v$pkgver-$_rev.tar.gz")
sha256sums=('6f8ac80f6c9100896aca117165c2df761551d6449602238f867d8c18181808e2')

build() {
	arch-meson "$pkgname-$pkgver-$_rev" build
	meson compile -C build
}

package() {
	meson install -C build --destdir "$pkgdir"
}
