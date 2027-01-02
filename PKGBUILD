# Maintainer: callmetango
# Contributor: Antonio Rojas <arojas@archlinux.org>

pkgname=sonic-frameworks-quick-ui
pkgver=6.33.0
pkgrel=1
pkgdesc='A QtQuick based components set'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-frameworks-quick-ui'
license=(
	'LGPL-2.0-only'
	'LGPL-3.0-only'
)
depends=(
	'glibc'
	'libgomp'
	'libstdc++'
	'qt6-base'
	'qt6-declarative'
	'qt6-svg'
)
makedepends=(
	'doxygen'
	'qt6-shadertools'
	'qt6-tools'
	'sonic-frameworks-cmake-modules'
)
provides=('kirigami')
conflicts=('kirigami')
groups=('sonicde-frameworks')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('c76cb39696d67089dbc72df02e3435c80c32c97c045b6a57155af25b139f15f5')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
