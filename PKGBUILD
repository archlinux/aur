# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=adept-math
pkgver=2.1.3
pkgrel=1
pkgdesc='Automatic differentiation and array library for C++'
arch=(x86_64)
url=https://github.com/rjhogan/Adept-2
license=(Apache-2.0)
depends=(glibc libgcc libstdc++ blas lapack)
makedepends=(gcc-fortran)
source=('adept-math-2.1.3.tar.gz::https://github.com/rjhogan/Adept-2/archive/refs/tags/v2.1.3.tar.gz')
sha256sums=(7a982e537db456df90a32d81b95d40cb69448fb41f78ca0f678f51e35d68118b)

prepare() {
  mv Adept-2-2.1.3 source
}

build() {
  cd source
  autoreconf -fi
  ./configure --prefix=/usr
  make
}

check() {
  make -C source check
}

package() {
  make -C source DESTDIR="$pkgdir" install
}
