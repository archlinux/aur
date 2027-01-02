# Maintainer: callmetango
# Contributor: Felix Yan <felixonmars@archlinux.org>
# Contributor: Antonio Rojas <arojas@archlinux.org>
# Contributor: Andrea Scarpino <andrea@archlinux.org>

pkgname=sonic-polkit-agent
pkgver=6.8.4
pkgrel=1
pkgdesc='Daemon providing a polkit authentication UI for SonicDE'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-polkit-agent'
license=('LGPL-2.0-or-later')
depends=(
	'glibc'
	'libstdc++'
	'qt6-base'
	'qt6-declarative'
	'sonic-frameworks-core-addons'
	'sonic-frameworks-crash-handler'
	'sonic-frameworks-dbus'
	'sonic-frameworks-internationalization'
	'sonic-frameworks-ipc'
	'sonic-frameworks-logging'
	'sonic-frameworks-notifications'
	'sonic-frameworks-quick-ui'
	'sonic-frameworks-windowsystem'
	'sonic-polkit'
)
makedepends=(
	'sonic-frameworks-cmake-modules'
	'sonic-frameworks-doctools'
)
provides=('polkit-kde-agent')
conflicts=('polkit-kde-agent')
groups=('sonicde')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('079b04945f8aee27b29df9658e9f61f87f276853eeb46954f6500ef0eefa9cb1')

build() {
	cmake -B build -S $pkgname-$pkgver \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
