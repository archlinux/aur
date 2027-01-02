# Maintainer: callmetango
# Contributor: Antonio Rojas <arojas@archlinux.org>
# Contributor: Andrea Scarpino <andrea@archlinux.org>

pkgname=sonic-connect
pkgver=26.12.0
pkgrel=1
pkgdesc='Adds communication between SonicDE and your smartphone'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-connect'
license=('GPL-2.0-or-later')
depends=(
	'dbus'
	'glibc'
	'kpeople'
	'libei'
	'libevdev'
	'libfakekey'
	'libstdc++'
	'libx11'
	'libxkbcommon'
	'libxtst'
	'openssl'
	'qt6-base'
	'qt6-connectivity'
	'qt6-declarative'
	'qt6-multimedia'
	'sh'
	'sonic-frameworks-app-info'
	'sonic-frameworks-color-scheme'
	'sonic-frameworks-core-addons'
	'sonic-frameworks-crash-handler'
	'sonic-frameworks-data-models'
	'sonic-frameworks-dbus'
	'sonic-frameworks-device-integration'
	'sonic-frameworks-gui-addons'
	'sonic-frameworks-icon-themes'
	'sonic-frameworks-internationalization'
	'sonic-frameworks-io'
	'sonic-frameworks-logging'
	'sonic-frameworks-modemmanager'
	'sonic-frameworks-notifications'
	'sonic-frameworks-package'
	'sonic-frameworks-progress-ui'
	'sonic-frameworks-qml-bridge'
	'sonic-frameworks-quick-desktop-style'
	'sonic-frameworks-quick-ui'
	'sonic-frameworks-quick-ui-addons'
	'sonic-frameworks-settings'
	'sonic-frameworks-settings-utils'
	'sonic-frameworks-status-notification'
	'sonic-frameworks-widgets-addons'
	'sonic-frameworks-windowsystem'
	'sonic-interface-libraries'
	'sonic-pulseaudio-library'
)
makedepends=('sonic-frameworks-cmake-modules')
optdepends=(
	'avahi: alternative mDNS discovery backend'
	'nautilus-python: Nautilus integration'
	'qt6-tools: for some runcommand plugin actions'
	'sshfs: remote filesystem browser'
)
provides=('kdeconnect')
conflicts=('kdeconnect')
groups=(
	'sonicde-applications'
	'sonicde-network'
)
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('51f1368cb3fb3a8bb477ebefc5a18af7283a8b182904e2a1a06f9a31b8434c7c')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
