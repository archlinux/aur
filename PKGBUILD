# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=gloo
pkgver=0.0.20261208.gf516f78
pkgrel=1
pkgdesc='Collective communications for distributed machine learning'
arch=(x86_64)
url=https://github.com/pytorch/gloo
license=(BSD-3-Clause)
depends=(glibc libgcc libstdc++)
makedepends=(cmake ninja)
checkdepends=(gtest)
source=('gloo-0.0.20261208.gf516f78.tar.gz::https://github.com/pytorch/gloo/archive/f516f7802acd854a69deea3dd91639709384d890.tar.gz')
sha256sums=(fbdd94529bcebe19e06bcc3d876c828b31a51e274a79950203fdb994730e79c5)

prepare() {
  mv gloo-f516f7802acd854a69deea3dd91639709384d890 source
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
