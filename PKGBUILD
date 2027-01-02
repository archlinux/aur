# Maintainer: callmetango
# Contributor: Antonio Rojas <arojas@archlinux.org>

pkgname=sonic-screenies
pkgver=6.8.4
pkgrel=1
pkgdesc='SonicDE screenshot capture utility'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-screenies'
license=('GPL-2.0-or-later')
depends=(
	'ffmpeg'
	'glibc'
	'libgcc'
	'libpulse'
	'libstdc++'
	'libxcb'
	'qt6-base'
	'qt6-declarative'
	'qt6-imageformats'
	'qt6-multimedia'
	'qt6-multimedia-ffmpeg'
	'sonic-frameworks-app-info'
	'sonic-frameworks-barcode'
	'sonic-frameworks-core-addons'
	'sonic-frameworks-crash-handler'
	'sonic-frameworks-dbus'
	'sonic-frameworks-gui-addons'
	'sonic-frameworks-internationalization'
	'sonic-frameworks-io'
	'sonic-frameworks-keybind'
	'sonic-frameworks-notifications'
	'sonic-frameworks-progress-ui'
	'sonic-frameworks-purpose'
	'sonic-frameworks-quick-ui'
	'sonic-frameworks-settings'
	'sonic-frameworks-settings-ui'
	'sonic-frameworks-status-notification'
	'sonic-frameworks-widgets-addons'
	'sonic-frameworks-windowsystem'
	'sonic-frameworks-xml-gui'
	'sonic-quick-image-editor'
	'tesseract'
	'xcb-util'
	'xcb-util-cursor'
	'xcb-util-image'
)
makedepends=(
	'opencv' # unused upstream, but still in CMakeLists
	'sonic-frameworks-cmake-modules'
	'sonic-frameworks-doctools'
)
provides=('spectacle')
conflicts=('spectacle')
groups=('sonicde')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('cf89b0bb5c099d54d1cd58d451ea2316d6e8ac05a5eb423ec2035ca7dc8ae186')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
