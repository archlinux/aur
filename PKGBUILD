# Maintainer: callmetango
# Contributor: Felix Yan <felixonmars@archlinux.org>
# Contributor: Antonio Rojas <arojas@archlinux.org>
# Contributor: Andrea Scarpino <andrea@archlinux.org>

pkgname=sonic-frameworks-device-integration
pkgver=6.33.0
pkgrel=1
pkgdesc='Hardware integration and detection'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-frameworks-device-integration'
license=(
	'LGPL-2.0-only'
	'LGPL-3.0-only'
)
depends=(
	'glibc'
	'libimobiledevice'
	'libplist'
	'libstdc++'
	'libudev.so'
	'media-player-info'
	'qt6-base'
	'udisks2'
	'upower'
	'util-linux-libs'
)
makedepends=(
	'doxygen'
	'qt6-declarative'
	'qt6-tools'
	'sonic-frameworks-cmake-modules'
)
optdepends=('qt6-declarative: QML bindings')
provides=('solid')
conflicts=('solid')
groups=('sonicde-frameworks')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('2a0baa951281ec9e6cf2e89646896acb7dff957967eb7f85849907873b5cd2ae')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
