# Maintainer: callmetango
# Contributor: Antonio Rojas <arojas@archlinux.org>

pkgname=sonic-silver-gtk
pkgver=6.8.4
pkgrel=1
pkgdesc='Silver widget theme for GTK 2 and 3'
arch=('any')
url='https://github.com/Sonic-DE/sonic-silver-gtk'
license=('LGPL-2.0-or-later')
depends=()
makedepends=(
	'python-cairo'
	'sassc'
	'sonic-frameworks-cmake-modules'
	'sonic-silver'
)
provides=('breeze-gtk')
conflicts=('breeze-gtk')
options=('!debug')
groups=('sonicde')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('12c5ff93fc9a470f3dd8a696283dbf485dd93e93df413f3ad7efc6de7916e5ce')

build(){
	cmake -B build -S "$pkgname-$pkgver"
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
