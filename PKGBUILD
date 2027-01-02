# Maintainer: callmetango
# Contributor: Felix Yan <felixonmars@archlinux.org>
# Contributor: Antonio Rojas <arojas@archlinux.org>
# Contributor: Andrea Scarpino <andrea@archlinux.org>

pkgname=sonic-frameworks-runner
pkgver=6.33.0
pkgrel=1
pkgdesc='Framework for providing different actions given a string query'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-frameworks-runner'
license=(
	'LGPL-2.0-only'
	'LGPL-3.0-only'
)
depends=(
	'glibc'
	'libstdc++'
	'qt6-base'
	'sonic-frameworks-core-addons'
	'sonic-frameworks-data-models'
	'sonic-frameworks-internationalization'
	'sonic-frameworks-ipc'
	'sonic-frameworks-logging'
	'sonic-frameworks-settings'
	'sonic-frameworks-windowsystem'
)
makedepends=(
	'doxygen'
	'qt6-tools'
	'sonic-frameworks-cmake-modules'
	'sonic-frameworks-doctools'
)
provides=('krunner')
conflicts=('krunner')
groups=('sonicde-frameworks')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('5531ea792074cca5ea979a4f85e6308569b4e476ccd9ced91ec59e1df05350b5')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
