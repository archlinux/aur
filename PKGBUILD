# Maintainer: callmetango
# Contributor: Felix Yan <felixonmars@archlinux.org>
# Contributor: Antonio Rojas <arojas@archlinux.org>
# Contributor: Andrea Scarpino <andrea@archlinux.org>

pkgname=sonic-terminal
pkgver=26.12.0
pkgrel=1
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-terminal'
pkgdesc='SonicDE terminal emulator'
license=(
	'GPL-2.0-or-later'
	'LGPL-2.0-or-later'
)
depends=(
	'glibc'
	'icu'
	'libssh'
	'libstdc++'
	'libxkbcommon'
	'qt6-base'
	'qt6-declarative'
	'qt6-multimedia'
	'sh'
	'sonic-frameworks-addons-downloader'
	'sonic-frameworks-app-info'
	'sonic-frameworks-bookmarks'
	'sonic-frameworks-color-scheme'
	'sonic-frameworks-core-addons'
	'sonic-frameworks-crash-handler'
	'sonic-frameworks-dbus'
	'sonic-frameworks-gui-addons'
	'sonic-frameworks-icon-themes'
	'sonic-frameworks-internationalization'
	'sonic-frameworks-io'
	'sonic-frameworks-ipc'
	'sonic-frameworks-keybind'
	'sonic-frameworks-logging'
	'sonic-frameworks-notification-settings'
	'sonic-frameworks-notifications'
	'sonic-frameworks-pseudo-terminal'
	'sonic-frameworks-qml-bridge'
	'sonic-frameworks-quick-desktop-style'
	'sonic-frameworks-quick-ui'
	'sonic-frameworks-settings'
	'sonic-frameworks-settings-ui'
	'sonic-frameworks-text-widgets'
	'sonic-frameworks-ui-components'
	'sonic-frameworks-widgets-addons'
	'sonic-frameworks-windowsystem'
	'sonic-frameworks-xml-gui'
)
makedepends=(
	'sonic-frameworks-cmake-modules'
	'sonic-frameworks-doctools'
)
optdepends=('sonic-frameworks-bookmarks-edit: to manage bookmarks')
provides=('konsole')
conflicts=('konsole')
groups=(
	'sonicde-applications'
	'sonicde-utilities'
)
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('703fd5ab5e1ce33d2c11d2f6e8b14ef5964d8b5e04c36de117d211dfe53eed99')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
