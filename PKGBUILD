# Maintainer: Benjamin Abendroth <braph93@gmx.de>

pkgname=nbfc-plasma
pkgver=0.1.0
pkgrel=1
pkgdesc="KDE Plasma 6 widget for NBFC-Linux"
arch=(x86_64)
url="https://github.com/nbfc-linux/nbfc-plasma"
license=(GPL-3.0-only)
depends=(qt6-base qt6-declarative)
makedepends=(cmake ninja)
source=("$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('944fe4ff014bf8567643d34b22072954211fbb36ff9b7272fd9199ac13169a5e')

build() {
	cmake -B "$srcdir/build" -S "$srcdir/$pkgname-$pkgver" -G Ninja \
		-DCMAKE_INSTALL_PREFIX=/usr
	cmake --build "$srcdir/build"
}

package() {
	DESTDIR="$pkgdir" cmake --install "$srcdir/build"
}

# vim:set ts=2 sw=2 et:
