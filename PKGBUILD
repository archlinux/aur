# Contributor: David Vachulka <archdvx@dxsolutions.org>

pkgname=dxirc-fox
pkgver=1.51.0
pkgrel=1
pkgdesc="A simple IRC client with FOX toolkit GUI only"
arch=('i686' 'x86_64')
url="https://dxirc.org"
license=("GPL")
depends=('fox' 'lua' 'openssl' 'dbus')
makedepends=('cmake' 'ninja')
conflicts=('dxirc' 'dxirc-qt')
source=(http://downloads.sourceforge.net/sourceforge/dxirc/dxirc-$pkgver.tar.gz)
md5sums=('fc71329e05b83af8f27a77b28996a15d')

build() {
  cmake -S dxirc-$pkgver -B build -G Ninja -DBUILD_QT=FALSE -DCMAKE_INSTALL_PREFIX='/usr'
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
