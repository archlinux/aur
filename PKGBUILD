# Maintainer: callmetango
# Contributor: Antonio Rojas <arojas@archlinux.org>

pkgname=xdg-desktop-portal-sonicde
pkgver=6.8.4
pkgrel=1
pkgdesc='X11 backend for xdg-desktop-portal using SonicDE and Qt'
arch=('x86_64')
url='https://github.com/Sonic-DE/xdg-desktop-portal-sonicde'
license=('LGPL-2.0-or-later')
depends=(
	'glibc'
	'libei'
	'libpipewire'
	'libstdc++'
	'libxcb'
	'libxkbcommon'
	'libxkbcommon-x11'
	'qt6-base'
	'qt6-declarative'
	'sonic-frameworks-app-info'
	'sonic-frameworks-core-addons'
	'sonic-frameworks-crash-handler'
	'sonic-frameworks-data-views'
	'sonic-frameworks-icon-themes'
	'sonic-frameworks-internationalization'
	'sonic-frameworks-io'
	'sonic-frameworks-io-fuse'
	'sonic-frameworks-keybind'
	'sonic-frameworks-notifications'
	'sonic-frameworks-qml-bridge'
	'sonic-frameworks-quick-ui'
	'sonic-frameworks-quick-ui-addons'
	'sonic-frameworks-settings'
	'sonic-frameworks-settings-utils'
	'sonic-frameworks-status-notification'
	'sonic-frameworks-windowsystem'
	'sonic-pipewire'
	'sonic-workspace' # QML
	'xcb-util'
	'xcb-util-image'
	'xcb-util-renderutil'
	'xcb-util-wm'
	'xdg-desktop-portal'
)
makedepends=('sonic-frameworks-cmake-modules')
provides=(
	'xdg-desktop-portal-impl'
	'xdg-desktop-portal-kde'
)
conflicts=('xdg-desktop-portal-kde')
groups=('sonicde')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('1cbdc85d65cd3b9d862ce93ae3284894fdfebeb57568f0ac07a6f666bc9feffd')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
