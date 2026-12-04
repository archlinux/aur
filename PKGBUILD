# Maintainer: Fred Mitchell <fred.mitchell@gmx.de>

pkgname=hekate
pkgver=0.3.0
pkgrel=1
pkgdesc='Header-only C++23 command-line parser with nested sub-commands'
arch=('any')
url='https://github.com/flajann2/hekate'
license=('MIT')
makedepends=('cmake')
checkdepends=('gtest')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('7cc4780d412c4b11e3b91d5821ec13f9870ea85e07470e21de8ca928dc3d50b3')

build() {
  cmake -B build -S "$pkgname-$pkgver" \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DHEKATE_ENABLE_EXAMPLES=OFF \
    -DHEKATE_ENABLE_TESTS=ON
  cmake --build build
}

check() {
  ctest --test-dir build --output-on-failure
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$pkgname-$pkgver/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 "$pkgname-$pkgver/README.org" -t "$pkgdir/usr/share/doc/$pkgname/"
}
