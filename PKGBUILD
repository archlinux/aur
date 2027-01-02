# Maintainer: callmetango
# Contributor: Antonio Rojas <arojas@archlinux.org>

pkgname=sonic-silver-sound-theme
pkgdesc='Ocean Sound Theme for SonicDE'
pkgver=6.8.4
pkgrel=1
arch=('any')
url='https://github.com/Sonic-DE/sonic-silver-sound-theme'
license=('LGPL-2.0-or-later')
depends=()
makedepends=(
	'qt6-base'
	'sonic-frameworks-cmake-modules'
)
provides=('ocean-sound-theme')
conflicts=('ocean-sound-theme')
options=('!debug')
groups=('sonicde')
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('0fa62f054b339b8b8cc199fb6fe106a143dd9088ee508aa8fe1435cb234def2a')

build() {
	cmake -B build -S $pkgname-$pkgver
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
