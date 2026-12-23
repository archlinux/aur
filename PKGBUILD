# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=gloo
pkgver=0.0.20261222.ga698969
pkgrel=1
pkgdesc='Collective communications for distributed machine learning'
arch=(x86_64)
url=https://github.com/pytorch/gloo
license=(BSD-3-Clause)
depends=(glibc libgcc libstdc++)
makedepends=(cmake ninja)
checkdepends=(gtest)
source=('gloo-0.0.20261222.ga698969.tar.gz::https://github.com/pytorch/gloo/archive/a6989692a038ea5c8758bf49d15373373f885dca.tar.gz')
sha256sums=(f41b5ed66a9f8a92aed88bda058b3190225703a4954784075a033bb2d693f3ae)

prepare() {
  mv gloo-a6989692a038ea5c8758bf49d15373373f885dca source
}

build() {
  cmake -S source -B build -G Ninja -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib -DBUILD_SHARED_LIBS=ON -DBUILD_TEST=ON \
    -DUSE_IBVERBS=OFF -DUSE_REDIS=OFF -DUSE_NCCL=OFF -DUSE_LIBUV=OFF
  cmake --build build
}

check() {
  build/gloo/test/gloo_test
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 source/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
