# Maintainer: Mark Collins <tera_1225 hat hotmail ðot com>

pkgname=vectorscan
pkgver=5.4.14
pkgrel=2
pkgdesc='Portable fork of hyperscan regular expression matching library'
arch=(x86_64)
url=https://github.com/VectorCamp/vectorscan
license=("BSD-3-Clause")
makedepends=(
  boost
  cmake
  ninja
  pcre
  ragel
  simde
)
depends=(
  libgcc
  libstdc++
  glibc
)
optdepends=(
  vectorscan-docs # local copy of the vectorscan API documentation
)
options=(!lto)
source=(
  "${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgname}/${pkgver}.tar.gz"
)
b2sums=('7061e7715909da4968e4778247319bd0aee9d5ca06fa1b7764fb516682dab785ec9216f1ed8446b4b766bd958956271caa5acc7a66741dfa7cf4b79d998d17d9')

build() {
  cd "${srcdir}"
  cmake -S "${pkgname}-${pkgname}-${pkgver}" -B build -G Ninja \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DBUILD_SHARED_LIBS=ON \
    -DBUILD_DOCS=OFF \
    -Wno-author
  cmake --build build
}

package() {
  cd "${srcdir}"
  DESTDIR="${pkgdir}" cmake --install build
  install -Dm 644 "${pkgname}-${pkgname}-${pkgver}/COPYING" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
