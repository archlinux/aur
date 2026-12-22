# Maintainer: Simon Wilper <sxw@chronowerks.de>

pkgname=libplctag
pkgver=2.7.3
pkgrel=1
pkgdesc='Portable and simple API for accessing Allen-Bradley and Modbus PLC data over Ethernet.'
arch=('x86_64')
url="https://github.com/kyle-github/$pkgname"
license=('GPL')
makedepends=('cmake')
source=(
  "$url/archive/v$pkgver.tar.gz"
  )

prepare() {
  cd "$pkgname-$pkgver"
}

build() {
  cd "$pkgname-$pkgver"
  mkdir build && cd build

  cmake \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr ".."

  make
}

package() {
  cd "$pkgname-$pkgver/build"
  make DESTDIR="$pkgdir/" install
}
sha256sums=('e7d4b6571c1e71ab64daecb933a053feb3f898a5397b80e72363b9dc90e7aae4')
