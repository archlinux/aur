# Maintainer: callmetango
# Contributor: Antonio Rojas <arojas@archlinux.org>
# Contributor: Felix Yan <felixonmars@archlinux.org>

pkgname=sonic-activity-manager-daemon
pkgver=6.8.4
pkgrel=1
pkgdesc='System service to manage user activities and track the usage patterns'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-activity-manager-daemon'
license=('LGPL-2.0-or-later')
depends=(
	'glibc'
	'libstdc++'
	'qt6-base'
	'sonic-frameworks-app-info'
	'sonic-frameworks-core-addons'
	'sonic-frameworks-crash-handler'
	'sonic-frameworks-internationalization'
	'sonic-frameworks-io'
	'sonic-frameworks-keybind'
	'sonic-frameworks-settings'
	'sonic-frameworks-xml-gui'
)
makedepends=(
	'boost'
	'sonic-frameworks-cmake-modules'
)
provides=('kactivitymanagerd')
conflicts=('kactivitymanagerd')
groups=('sonicde')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('8070134a6a81cbb4c79cb6962e98015067a22056f73a0177736a4b9763a4305e')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
