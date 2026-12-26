# Contributor: David Vachulka <archdvx@dxsolutions.org>

pkgname=dxirc
pkgver=1.51.0
pkgrel=1
pkgdesc="A simple IRC client"
arch=('i686' 'x86_64')
url="https://dxirc.org"
license=('GPL-3.0-or-later')
depends=('fox' 'lua' 'qt6-base' 'qt6-multimedia' 'openssl')
makedepends=('cmake' 'ninja')
source=(http://downloads.sourceforge.net/sourceforge/$pkgname/$pkgname-$pkgver.tar.gz)
md5sums=('fc71329e05b83af8f27a77b28996a15d')

build() {
  cmake -S $pkgname-$pkgver -B build -G Ninja -DCMAKE_INSTALL_PREFIX='/usr'
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
