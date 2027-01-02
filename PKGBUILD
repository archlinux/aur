# Maintainer: callmetango
# Contributor: Felix Yan <felixonmars@archlinux.org>
# Mainrainer: Antonio Rojas <arojas@archlinux.org>

pkgname=sonic-frameworks-modemmanager
pkgver=6.33.0
pkgrel=1
pkgdesc='Qt wrapper for ModemManager DBus API'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-frameworks-modemmanager'
license=(
	'LGPL-2.0-only'
	'LGPL-3.0-only'
)
depends=(
	'glibc'
	'libstdc++'
	'modemmanager'
	'qt6-base'
)
makedepends=(
	'doxygen'
	'qt6-tools'
	'sonic-frameworks-cmake-modules'
)
provides=('modemmanager-qt')
conflicts=('modemmanager-qt')
groups=('sonicde-frameworks')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('b249c0c5da6d3bd2d6ddd19977b54b5613e7668e4c6a6b8c94773f39cb082687')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
