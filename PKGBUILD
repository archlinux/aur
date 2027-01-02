# Maintainer: callmetango

pkgname=sonic-frameworks-init-info
pkgver=6.33.0
pkgrel=1
pkgdesc='Runtime detection of the init system and seat manager for SonicDE'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-frameworks-init-info'
license=('GPL-2.0-or-later')
depends=(
	'glibc'
	'libstdc++'
	'qt6-base'
	'sonic-frameworks-logging'
)
makedepends=('sonic-frameworks-cmake-modules')
groups=('sonicde-frameworks')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('812ab8d7ba6a376bcc6447b82c97592d7b2351f2c22b9d5eb702dbb96c007c52')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
