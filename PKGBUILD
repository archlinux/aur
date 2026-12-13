# Maintainer: workonfire <kolucki62@gmail.com>

_pkgname=stackslib
pkgname=python-stackslib
pkgver=1.2.1
pkgrel=1
pkgdesc="UNO card game engine and multiplayer server"
arch=('any')
url="https://github.com/workonfire/stackslib"
license=('GPL-3.0-or-later')
depends=('python' 'python-websockets')
makedepends=('meson')
source=("${_pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('9df3635a375321e1debd112dac49048e5a3b17f2e91b00767db7b8de141dc937')

build() {
	arch-meson "${_pkgname}-${pkgver}" build
	meson compile -C build
}

check() {
	meson test -C build --print-errorlogs
}

package() {
	meson install -C build --destdir "$pkgdir"
	install -Dm644 "${_pkgname}-${pkgver}/LICENSE" "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"
}

