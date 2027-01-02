# Maintainer: callmetango
# Contributor:Antonio Rojas <arojas@archlinux.org>

pkgname=sonic-pulseaudio-library
pkgver=1.9.0
pkgrel=1
pkgdesc='Qt bindings for libpulse'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-pulseaudio-library'
license=(
	'LGPL-2.1-only'
	'LGPL-3.0-only'
)
depends=(
	'glibc'
	'libpulse'
	'libstdc++'
	'qt6-base'
)
makedepends=('sonic-frameworks-cmake-modules')
provides=('pulseaudio-qt')
conflicts=('pulseaudio-qt')
groups=('sonicde')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('d51e359436ab30a6b78658f40515da66cd6cf580471bca7b8fed37cdea729202')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
