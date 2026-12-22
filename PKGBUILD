# Maintainer: Davide Gerhard <rainbow@irh.it>

pkgname=freedv-rade
_pkgname=rade_c
pkgver=2.0.0
pkgrel=1
pkgdesc="Digital Voice for Radio Amateurs - RADE codec"
arch=('x86_64' 'aarch64')
license=('BSD-2-Clause')
url="https://freedv.org/"
depends=('glibc')
makedepends=('cmake')
provides=('librade.so')
_opus_version=1.6.1
_opus_sh256=6ffcb593207be92584df15b32466ed64bbec99109f007c82205f0194572411a1
source=(
  "${pkgname}-${pkgver}.tar.gz::https://github.com/freedv/$_pkgname/archive/refs/tags/v$pkgver.tar.gz"
  "opus-${_opus_version}.tar.gz::https://downloads.xiph.org/releases/opus/opus-${_opus_version}.tar.gz"
)
sha512sums=('12a9e6c33abb280b291ec161c5712dd1d48e9e78c3de86bf3b121531913de1079020cd3c7131492a514b1ffd039bbdf42f841ad646159e18710152c94edf8cf0'
            '93742e86b2eb222808a5055e62627d142e6e7347b3d5aebb4d39b45df78ed7d437746c51eb24d724a7c865d064e9d16f4541a4ce6a82fcf7dcc23427d2252e16')

build() {
  cmake -B build -S "$_pkgname-$pkgver" \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DOPUS_URL=${srcdir}/opus-${_opus_version}.tar.gz \
    -DOPUS_URL_HASH=SHA256=${_opus_sh256}

  make -C build
}

package() {
  make -C build DESTDIR="$pkgdir" install
}
