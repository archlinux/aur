# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=cppnumericalsolvers
pkgdesc='Header-only C++ numerical optimization solvers using Eigen'
pkgver=2.0.0
pkgrel=1
url=https://github.com/PatWie/CppNumericalSolvers
arch=(any)
license=(MIT)
checkdepends=(gtest)
makedepends=(cmake ninja)
depends=(eigen)
source=('cppnumericalsolvers-a48e4e719a03803b8d952842a84ed64db5b096b7.tar.gz::https://github.com/PatWie/CppNumericalSolvers/archive/a48e4e719a03803b8d952842a84ed64db5b096b7.tar.gz')
sha256sums=(adad4818696ac22f6770ba2dafe16d2c656f2113b71cef271f1791a19439fb17)

prepare() {
  mv CppNumericalSolvers-a48e4e719a03803b8d952842a84ed64db5b096b7 source
}

build() {
  cmake -S source -B build -G Ninja -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_BUILD_TYPE=None -DCMAKE_INSTALL_LIBDIR=lib -DBUILD_TESTS=ON
  cmake --build build
}

check() {
  ctest --test-dir build --output-on-failure
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 source/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
