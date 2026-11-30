pkgname=rapidcsv
pkgver=9.09
pkgrel=1
pkgdesc="C++ CSV parser library"
arch=('any')
url="https://github.com/d99kris/rapidcsv"
license=('BSD')
makedepends=('cmake')
source=($pkgver-$pkgname.tar.gz::https://github.com/d99kris/rapidcsv/archive/refs/tags/v${pkgver}.tar.gz
        fix-install-dirs.patch)
sha256sums=('8f122a0dfba97c58a283c9e07ea9fd1ab0c95c0712a05a96871cf08134ee3d08'
            'dbe9a63fbecc4f8653b6e79b80ac298ff8cc6619614923a1346720e22ef5f101')

prepare() {
  cd $pkgname-$pkgver
  patch -p1 -i "$srcdir/fix-install-dirs.patch"
}

build() {
  rm -rf build
  local cmake_options=(
    -B build
    -S $pkgname-$pkgver
    -W no-dev
    -D CMAKE_BUILD_TYPE=None
    -D CMAKE_INSTALL_PREFIX=/usr
  )
  cmake "${cmake_options[@]}"
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
