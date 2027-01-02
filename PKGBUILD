# Maintainer: callmetango
# Contributor: Antonio Rojas <arojas@archlinux.org>

pkgname=sonic-welcome-center
pkgver=6.8.4
pkgrel=1
pkgdesc='A friendly onboarding wizard for SonicDE'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-welcome-center'
license=('LGPL-2.0-or-later')
depends=(
	'glibc'
	'knewstuff' # org.kde.knewstuff-dialog
	'libstdc++'
	'qt6-base'
	'qt6-declarative'
	'sonic-frameworks-app-info'
	'sonic-frameworks-core-addons'
	'sonic-frameworks-crash-handler'
	'sonic-frameworks-dbus'
	'sonic-frameworks-internationalization'
	'sonic-frameworks-io'
	'sonic-frameworks-keybind'
	'sonic-frameworks-progress-ui'
	'sonic-frameworks-quick-ui'
	'sonic-frameworks-quick-ui-addons'
	'sonic-frameworks-settings'
	'sonic-frameworks-settings-utils'
	'sonic-frameworks-svg'
	'sonic-frameworks-user-feedback'
	'sonic-frameworks-windowsystem'
	'sonic-interface-libraries'
	'sonic-network-manager'
)
makedepends=('sonic-frameworks-cmake-modules')
provides=('plasma-welcome')
conflicts=('plasma-welcome')
groups=('sonicde')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('f029cc290cb3601d332294bd234d360fd0be69b71fd4f6977c7d719d8ed98895')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
