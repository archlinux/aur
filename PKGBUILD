# Maintainer: callmetango
# Contributor: Balló György <ballogyor+arch at gmail dot com>
# Contributor: Devin Lin <devin@kde.org>

: "${USE_SYSTEMD:=1}"

pkgname=sonic-mobile-interface
pkgver=6.8.4
pkgrel=1
pkgdesc='SonicDE interface for mobile devices'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-mobile-interface'
license=('GPL-3.0-or-later')
depends=(
	'bash'
	'glibc'
	'libgcc'
	'libstdc++'
	'libudev.so'
	'libxcb'
	'plasma-nano'
	'qcoro'
	'qt6-base'
	'qt6-declarative'
	'qt6-multimedia'
	'qt6-multimedia-ffmpeg'
	'qt6-sensors'
	'sonic-audio-applet-pulse'
	'sonic-file-search-ui'
	'sonic-frameworks-addons-downloader'
	'sonic-frameworks-app-info'
	'sonic-frameworks-auth'
	'sonic-frameworks-bluetooth'
	'sonic-frameworks-core-addons'
	'sonic-frameworks-data-models'
	'sonic-frameworks-dbus'
	'sonic-frameworks-device-integration'
	'sonic-frameworks-internationalization'
	'sonic-frameworks-io'
	'sonic-frameworks-logging'
	'sonic-frameworks-modemmanager'
	'sonic-frameworks-networkmanager'
	'sonic-frameworks-notifications'
	'sonic-frameworks-package'
	'sonic-frameworks-progress-ui'
	'sonic-frameworks-qml-bridge'
	'sonic-frameworks-quick-ui'
	'sonic-frameworks-quick-ui-addons'
	'sonic-frameworks-settings'
	'sonic-frameworks-settings-utils'
	'sonic-frameworks-svg'
	'sonic-frameworks-windowsystem'
	'sonic-interface-libraries'
	'sonic-keyboard'
	'sonic-network-manager'
	'sonic-power-management'
	'sonic-screen-library'
	'sonic-silver'
	'sonic-terminal-tools'
	'sonic-win'
	'sonic-workspace'
)
makedepends=(
	'libepoxy'
	'sonic-activities'
	'sonic-frameworks-cmake-modules'
	'sonic-frameworks-keybind'
	'vulkan-headers'
)
optdepends=(
	'plasma-settings: System settings'
	'sonic-bluetooth-runtime: Bluetooth management'
	'sonic-screen: Screen management'
)
((USE_SYSTEMD)) || optdepends+=(
	'esettingsd: timedate1 service for dinit, runit or s6'
	'openrc-settingsd: timedate1 service for OpenRC'
)
provides=('plasma-mobile')
conflicts=('plasma-mobile')
groups=('sonicde')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('ae984cadbc03cb38823843564e92039d481fc84f8d94ee4050fb7234e4d921ba')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}

