# Contributor: David Vachulka <archdvx@dxsolutions.org>

pkgname=dxirc-qt
pkgver=1.51.0
pkgrel=1
pkgdesc="A simple IRC client with Qt GUI only"
arch=('i686' 'x86_64')
url="https://dxirc.org"
license=('GPL-3.0-or-later')
depends=('qt6-base' 'qt6-multimedia' 'lua' 'openssl')
makedepends=('cmake' 'ninja')
conflicts=('dxirc' 'dxirc-fox')
source=(http://downloads.sourceforge.net/sourceforge/dxirc/dxirc-$pkgver.tar.gz)
md5sums=('fc71329e05b83af8f27a77b28996a15d')

build() {
  cmake -S dxirc-$pkgver -B build -G Ninja -DBUILD_FOX=FALSE -DCMAKE_INSTALL_PREFIX='/usr'
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
