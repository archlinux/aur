# Maintainer: callmetango

pkgname=sonic-frameworks-logging
pkgver=6.33.0
pkgrel=1
pkgdesc='Logging library for SonicDE with per-program log files and journald support'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-frameworks-logging'
license=('GPL-2.0-or-later')
depends=(
	'glibc'
	'libstdc++'
	'qt6-base'
)
makedepends=('sonic-frameworks-cmake-modules')
groups=('sonicde-frameworks')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('0c6c65bf2f80a57784359771744789271b8667f734d5457447dea7a2f10bcd75')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
