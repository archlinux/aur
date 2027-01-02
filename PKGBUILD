# Maintainer: callmetango
# Contributor: Felix Yan <felixonmars@archlinux.org>
# Contributor: Antonio Rojas <arojas@archlinux.org>
# Contributor: Andrea Scarpino <andrea@archlinux.org>

pkgname=sonic-frameworks-via
pkgver=6.33.0
pkgrel=1
pkgdesc='Desktop keyboard configurator for QMK keyboards'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-frameworks-via'
license=(
	'BSD-2-Clause'
	'LGPL-2.1-only'
	'LGPL-3.0-only'
)
depends=(
	'glibc'
	'hidapi'
	'libstdc++'
	'qt6-base'
)
makedepends=('sonic-frameworks-cmake-modules')
groups=('sonicde-frameworks')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('17e022ae7bbcf49f3bdbbcf5059474fa6b7b4c698afb33eb76bbcf937e845156')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
