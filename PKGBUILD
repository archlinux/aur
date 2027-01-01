# Maintainer: callmetango

pkgname=sonic-breeze-sddm
pkgver=6.8.4
pkgrel=1
pkgdesc="Sonic Breeze SDDM Theme"
arch=(x86_64)
url='https://github.com/Sonic-DE/sonic-breeze-sddm'
license=('LGPL-2.0-or-later')
depends=(sonic-workspace)
makedepends=(sonic-frameworks-cmake-modules)
options=('!debug')
groups=(sonicde)
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('7208a93a32fd174348c3b382f62c8b70f2b62c280549a3b040e4b38f39db00f9')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}
