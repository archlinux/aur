# Maintainer: callmetango
# Contributor: Felix Yan <felixonmars@archlinux.org>
# Contributor: Antonio Rojas <arojas@archlinux.org>
# Contributor: Andrea Scarpino <andrea@archlinux.org>

pkgname=sonic-silver-icons
pkgver=6.33.0
pkgrel=1
pkgdesc='Silver icon theme'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-silver-icons'
license=(
	'LGPL-3.0-or-later'
	'LGPL-2.1-only'
)
depends=(
	'glibc'
	'qt6-base'
)
makedepends=(
	'python-lxml'
	'sonic-frameworks-cmake-modules'
)
provides=('breeze-icons')
conflicts=('breeze-icons')
replaces=('sonic-frameworks-silver-icons')
options=('!debug')
groups=('sonicde-frameworks')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('31ad9335abf1f82ce4c9929f92ca2c59587ab26692c8bbdb75221e7083bd3b14')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBINARY_ICONS_RESOURCE=ON \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
