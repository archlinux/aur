# Maintainer: Manuel Hüsers <aur@huesers.de>
# Contributor: Leo sk <sk.griffinix@gmail.com>

pkgname=sierra-breeze-enhanced
_pkgname=SierraBreezeEnhanced
pkgver=3.1.0
pkgrel=1
pkgdesc="A kwin decoration with support for transparency, rounded corners, multiple titlebar button presets and more"
arch=('x86_64')
url="https://github.com/axtaylor/${_pkgname,,}"
license=('GPL-3.0-or-later')
depends=('kwin>=6.3' 'qt6-base>=6.6')
makedepends=('cmake' 'extra-cmake-modules')
source=("${url}/archive/V.${pkgver}/${pkgname}-V.${pkgver}.tar.gz")
sha512sums=('70a6f7a3f9165b34479989ee87d2528acc911be015f91f3fdea1d71aa425082e3b2748d52cc4e4a916140b3250057d051cb4b83ad92daefb38fe1424cdcff6ed')

build() {
	cmake -B build -S "${_pkgname}-V.${pkgver}" \
		-DCMAKE_INSTALL_PREFIX=/usr \
		-DCMAKE_BUILD_TYPE=Release \
		-DKDE_INSTALL_LIBDIR=lib \
		-DBUILD_TESTING=OFF \
		-DKDE_INSTALL_USE_QT_SYS_PATHS=ON \
		-Wno-dev
}

package() {
	#DESTDIR="$pkgdir" cmake --install build
	make -C build DESTDIR="$pkgdir" install
}
