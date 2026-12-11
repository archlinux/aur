# Maintainer: Fred Mitchell <fred.mitchell@gmx.de>

pkgname=hekate
pkgver=0.3.1
pkgrel=1
pkgdesc='Header-only C++23 command-line parser with nested sub-commands'
arch=('any')
url='https://github.com/flajann2/hekate'
license=('MIT')
makedepends=('cmake')
checkdepends=('gtest')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('1bee26933533c6fc6bfffb7eeda7c0ad44297f4baadb88f7ea2f1cc9973d5ff0')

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
