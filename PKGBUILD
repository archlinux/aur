# Maintainer: Andreas Baumann <mail@andreasbaumann.cc>

pkgname=lundukespace
pkgver=0.1.1
pkgrel=2
# upstream tags a Debian-style packaging revision on top of the 0.1.0 release
_rev=2
pkgdesc="One-player vector arcade space shooter for the Lunduke Computer Operating System (LCOS)"
arch=('x86_64')
url="https://github.com/BryanLunduke/LundukeSpace"
license=('GPL-3.0-or-later')
depends=('sdl3' 'cairo' 'hicolor-icon-theme')
makedepends=('meson' 'ninja' 'python')
_srcdir="LundukeSpace-$pkgver-$_rev"
source=("$pkgname-$pkgver-$_rev.tar.gz::$url/archive/refs/tags/v$pkgver-$_rev.tar.gz")
sha256sums=('b31947c25e1f9213aeb51df7542b4bf525ccd036f0924679bd588407c1739f70')

build() {
	arch-meson "$_srcdir" build
	meson compile -C build
}

check() {
	# upstream's own suite runs headless (SDL_VIDEODRIVER=dummy), no xvfb needed
	meson test -C build --print-errorlogs
}

package() {
	meson install -C build --destdir "$pkgdir"
}
