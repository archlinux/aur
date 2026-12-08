# Maintainer: Yiğit Salar <yigit (dot) salar7 (at) gmail (dot) com>
# Maintainer: Bruno Bollos Correa <bollos (at) outlook (dot) com (dot) br>

pkgname=libremines
pkgver=3.1.0
pkgrel=1
pkgdesc="A Free/Libre and Open Source Software Qt based Minesweeper game available for GNU/Linux and FreeBSD"
arch=('x86_64')
url="https://github.com/Bollos00/LibreMines"
license=('GPL-3.0-or-later')
groups=()
depends=('hicolor-icon-theme')
makedepends=('cmake' 'qt6-base' 'qt6-svg' 'qt6-multimedia')
provides=('libremines')
conflicts=('libremines')
source=("LibreMines-$pkgver.tar.gz::https://github.com/Bollos00/LibreMines/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('ab75013750b7f31c0b88cb39ccdc511c270bff5e3c3ed0ea1e38e2cfe6472cf4')

build() {
	cd $srcdir/LibreMines-$pkgver
	mkdir -p builddir && cd builddir
	cmake -DCMAKE_INSTALL_PREFIX=/usr ..
	make
}

package() {
	cd $srcdir/LibreMines-$pkgver/builddir
	make DESTDIR="$pkgdir" install
}
