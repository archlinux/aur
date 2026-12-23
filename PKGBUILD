# Maintainer: Alexander Lambrou <alexanderlambrou0602@gmail.com>

pkgname=llama-cpp-tools
pkgver=0.2.0
pkgrel=1
pkgdesc="C++ llama.cpp function calling tool registry"
arch=('x86_64')
url="https://github.com/lambroulabs/llama-cpp-tools"
license=('MIT')
depends=('glibc' 'gcc-libs' 'nlohmann-json')
makedepends=('cmake' 'make' 'gcc')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('a67dce63d7a18497bd42c5430919f9a446e8b35a37ae7f9e1975cba66f375829')

build() {
  cd "$srcdir/$pkgname-$pkgver"
  cmake -B build -S . \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DBUILD_TESTS=OFF \
    -DLCT_RELEASE_TAG="v$pkgver"
  cmake --build build
}

package() {
  cd "$srcdir/$pkgname-$pkgver"
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
