# Maintainer: Benjamin Abendroth <braph93@gmx.de>

pkgname=nbfc-plasma
pkgver=0.2.0
pkgrel=1
pkgdesc="KDE Plasma 6 widget for NBFC-Linux"
arch=('x86_64')
url="https://github.com/nbfc-linux/nbfc-plasma"
license=('GPL-3.0-or-later')
# fix: namcap E: Dependency glibc/libgcc/libstdc++/hicolor-icon-theme detected
# and not included -- the C++/C runtime sonames (libc.so.6, libgcc_s.so.1,
# libstdc++.so.6) and the hicolor icon hierarchy need explicit runtime deps.
depends=('qt6-base' 'qt6-declarative' 'glibc' 'libgcc' 'libstdc++' 'hicolor-icon-theme')
makedepends=('cmake' 'ninja')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('0372ecb5013f69174e53c4f121080bb4a1b182077b45090b7cd5aa2ef78c687f')

build() {
	cmake -B "$srcdir/build" -S "$srcdir/$pkgname-$pkgver" -G Ninja \
		-DCMAKE_INSTALL_PREFIX=/usr
	cmake --build "$srcdir/build"
}

package() {
	DESTDIR="$pkgdir" cmake --install "$srcdir/build"
}

# vim:set ts=2 sw=2 et:
