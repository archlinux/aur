# Maintainer: callmetango
# Contributor: Antonio Rojas <arojas@archlinux.org>

pkgname=sonic-frameworks-feeds
pkgver=6.33.0
pkgrel=1
pkgdesc='RSS/Atom parser library'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-frameworks-feeds'
license=(
	'LGPL-2.0-only'
	'LGPL-3.0-only'
)
depends=(
	'glibc'
	'libgcc'
	'libstdc++'
	'qt6-base'
	'sonic-frameworks-text-codec'
)
makedepends=(
	'doxygen'
	'qt6-tools'
	'sonic-frameworks-cmake-modules'
)
provides=('syndication')
conflicts=('syndication')
groups=('sonicde-frameworks')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('ad67bbb7b74b066b31185e3c263f677b96eefffbb4ba6c70d0a0ce03224c779b')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
