# Maintainer: callmetango
# Contributor: Felix Yan <felixonmars@archlinux.org>
# Contributor: Antonio Rojas <arojas@archlinux.org>
# Contributor: Andrea Scarpino <andrea@archlinux.org>

pkgname=sonic-frameworks-notifications
pkgver=6.33.0
pkgrel=1
pkgdesc='Abstraction for system notifications'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-frameworks-notifications'
license=(
	'LGPL-2.0-only'
	'LGPL-3.0-only'
)
depends=(
	'glibc'
	'libcanberra'
	'libstdc++'
	'qt6-base'
	'sonic-frameworks-settings'
)
makedepends=(
	'doxygen'
	'python-build'
	'python-setuptools'
	'qt6-declarative'
	'sonic-frameworks-cmake-modules'
	'sonic-pyside6'
	'sonic-shiboken6-generator'
)
optdepends=(
	'qt6-declarative: QML bindings'
	'sonic-pyside6: Python bindings'
)
provides=('knotifications')
conflicts=('knotifications')
groups=('sonicde-frameworks')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('ef2743cee93cb9114b268c24930afe0ea0378f11b5fe5e39627fa77985e995d0')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
