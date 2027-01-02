# Maintainer: callmetango
# Contributor: Felix Yan <felixonmars@archlinux.org>
# Contributor: Antonio Rojas <arojas@archlinux.org>
# Contributor: Andrea Scarpino <andrea@archlinux.org>

: "${USE_SYSTEMD:=1}"

pkgname=sonic-power-management
pkgver=6.8.4
pkgrel=1
pkgdesc='Manages the power consumption settings of a SonicDE Shell'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-power-management'
license=('LGPL-2.0-or-later')
depends=(
	'ddcutil'
	'glibc'
	'libstdc++'
	'libudev.so'
	'qcoro'
	'qt6-base'
	'qt6-declarative'
	'sonic-activities'
	'sonic-frameworks-app-info'
	'sonic-frameworks-auth'
	'sonic-frameworks-core-addons'
	'sonic-frameworks-crash-handler'
	'sonic-frameworks-data-models'
	'sonic-frameworks-dbus'
	'sonic-frameworks-device-integration'
	'sonic-frameworks-idle-tracker'
	'sonic-frameworks-internationalization'
	'sonic-frameworks-keybind'
	'sonic-frameworks-notifications'
	'sonic-frameworks-package'
	'sonic-frameworks-quick-ui'
	'sonic-frameworks-settings'
	'sonic-frameworks-settings-utils'
	'sonic-frameworks-xml-gui'
	'sonic-interface-libraries'
	'sonic-screen-library'
	'sonic-workspace'
)
makedepends=(
	'sonic-frameworks-cmake-modules'
	'sonic-frameworks-doctools'
)
optdepends=(
	'power-profiles-daemon: power profiles support'
	'tlp: alternative power profiles support'
	'sonic-system-info: for the Energy Information KCM'
)
((USE_SYSTEMD)) || optdepends+=(
	'elogind: login1 service for session tracking and power-management inhibition'
)
provides=('powerdevil')
conflicts=('powerdevil')
groups=('sonicde')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('0e9f8bf61683d4fff11e844a7bc1b98fcc9fc40245fef28a38f4aab10f310c04')

build() {
	cmake -B build  -S $pkgname-$pkgver \
		-DKDE_INSTALL_LIBEXECDIR=lib \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
