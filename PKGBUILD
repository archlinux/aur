# Maintainer: callmetango
# Contributor: Felix Yan <felixonmars@archlinux.org>
# Contributor: Antonio Rojas <arojas@archlinux.org>
# Contributor: Andrea Scarpino <andrea@archlinux.org>

pkgname=sonic-exiv2-library
pkgver=26.12.0
pkgrel=1
pkgdesc='A library to manipulate pictures metadata'
url='https://github.com/Sonic-DE/sonic-exiv2-library'
arch=('x86_64')
license=(
	'GPL-2.0-or-later'
	'LGPL-2.0-or-later'
)
depends=(
	'exiv2'
	'glibc'
	'libgcc'
	'libstdc++'
	'qt6-base'
)
makedepends=('sonic-frameworks-cmake-modules')
provides=('libkexiv2')
conflicts=('libkexiv2')
groups=('sonicde')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('1470880e961efc473fc2da91c9b7236b73a20d7f286cb63da870a8f473167305')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
