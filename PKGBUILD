# Maintainer: callmetango
# Contributor: Antonio Rojas <arojas@archlinux.org>

pkgname=sonic-thunderbolt
pkgver=6.8.4
pkgrel=1
pkgdesc='SonicDE integration for controlling Thunderbolt devices'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-thunderbolt'
license=('LGPL-2.0-or-later')
depends=(
	'bolt'
	'glibc'
	'libgcc'
	'libstdc++'
	'qt6-base'
	'qt6-declarative'
	'sonic-frameworks-core-addons'
	'sonic-frameworks-dbus'
	'sonic-frameworks-internationalization'
	'sonic-frameworks-notifications'
	'sonic-frameworks-quick-ui'
	'sonic-frameworks-settings-utils'
)
makedepends=('sonic-frameworks-cmake-modules')
provides=('plasma-thunderbolt')
conflicts=('plasma-thunderbolt')
groups=('sonicde')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('33ade3e8e2d967a3c88c4dee46ca7f85db11211863206e7d714663f192cb40b7')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
