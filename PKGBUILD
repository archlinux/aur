# Maintainer: callmetango
# Contributor: Felix Yan <felixonmars@archlinux.org>
# Contributor: Antonio Rojas <arojas@archlinux.org>
# Contributor: Andrea Scarpino <andrea@archlinux.org>

pkgname=sonic-workspace-wallpapers
pkgver=6.8.4
pkgrel=1
pkgdesc='Additional wallpapers for the Sonic Workspace'
arch=('any')
url='https://github.com/Sonic-DE/sonic-workspace-wallpapers'
license=('LGPL')
makedepends=(
	'qt6-base'
	'sonic-frameworks-cmake-modules'
)
options=('!debug')
groups=('sonicde')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('b904444ec93c6831502836698f0d74c470216045038c3910ea7fae4da9279454')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
