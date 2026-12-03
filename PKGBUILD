# Maintainer: Andreas Baumann <mail@andreasbaumann.cc>

pkgname=lundukespace
pkgver=0.1.0
pkgrel=2
# upstream tags a Debian-style packaging revision on top of the 0.1.0 release
_rev=1
pkgdesc="One-player vector arcade space shooter for the Lunduke Computer Operating System (LCOS)"
arch=('x86_64')
url="https://github.com/BryanLunduke/LundukeSpace"
license=('GPL-3.0-or-later')
depends=('sdl3' 'cairo')
makedepends=('meson' 'ninja' 'python')
_srcdir="LundukeSpace-$pkgver-$_rev"
source=("$pkgname-$pkgver-$_rev.tar.gz::$url/archive/refs/tags/v$pkgver-$_rev.tar.gz")
sha256sums=('305f87b40a0c17aa35a4106c968b492394b2442ff04050b1aff3e53d569b535d')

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
