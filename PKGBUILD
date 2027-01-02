# Maintainer: callmetango
# Contributor: Felix Yan <felixonmars@archlinux.org>
# Contributor: Antonio Rojas <arojas@archlinux.org>
# Contributor: Andrea Scarpino <andrea@archlinux.org>

pkgname=sonic-file-search-ui
pkgver=6.8.4
pkgrel=1
pkgdesc='A dedicated search application for SonicDE'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-file-search-ui'
license=('LGPL-2.0-or-later')
depends=(
	'glibc'
	'libstdc++'
	'qt6-base'
	'qt6-declarative'
	'sonic-frameworks-core-addons'
	'sonic-frameworks-internationalization'
	'sonic-frameworks-quick-ui'
	'sonic-frameworks-runner'
	'sonic-frameworks-settings'
	'sonic-frameworks-svg'
	'sonic-interface-libraries'
)
makedepends=('sonic-frameworks-cmake-modules')
provides=('milou')
conflicts=('milou')
groups=('sonicde')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('9aa7d197ea37a4af05f84a9d40d0b04af6bfe686cf878ec514ef351156cc0738')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
