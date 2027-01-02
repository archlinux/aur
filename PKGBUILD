# Maintainer: callmetango

pkgname=sonic-frameworks-ipc
pkgver=6.33.0
pkgrel=1
pkgdesc='Peer-to-peer inter-process communication over Unix domain sockets for SonicDE'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-frameworks-ipc'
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
sha256sums=('adfd38999a89861eb2633c30493e6a5c3c06f72cf447259939a1d9f4fa882ee4')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
