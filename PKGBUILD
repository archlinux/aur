# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=lbfgspp
pkgver=0.4.0
pkgrel=1
pkgdesc='Header-only C++ library for L-BFGS and box-constrained optimization'
arch=('any')
url='https://github.com/yixuan/LBFGSpp'
license=('MIT')
depends=('eigen>=3.0')
makedepends=('cmake')
source=("LBFGSpp-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        'cmake-checks.patch'
        'eigen5.patch')
sha256sums=('39c4aaebd8b94ccdc98191d51913a31cddd618cc0869d99f07a4b6da83ca6254'
            'ea0e5fa5e6f55407fa9cb83425509c32d691f2cfe58ffcf021b753e34b5f68b6'
            '292a0e68d3c653e41f11ba7e5c1c11f7101b81c9f86c45688260fc82510612f0')

prepare() {
  cd "LBFGSpp-$pkgver"
  # Run upstream examples with assertions and export architecture-neutral headers.
  patch -Np1 -i "$srcdir/cmake-checks.patch"
  # Eigen 5 retains Eigen3::Eigen but its CMake version file rejects major 3.
  patch -Np1 -i "$srcdir/eigen5.patch"
}

build() {
  cmake -S "LBFGSpp-$pkgver" -B build \
    -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=None
  cmake --build build
}

check() {
  ctest --test-dir build --output-on-failure
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "LBFGSpp-$pkgver/LICENSE.md" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
