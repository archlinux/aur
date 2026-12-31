# Maintainer: tocic <tocic at protonmail dot ch>
# Contributor: chn <g897331845@gmail.com>

pkgname=cista
pkgver=0.18
pkgrel=1
pkgdesc="Simple, high-performance, zero-copy C++ serialization & reflection library"
arch=("any")
url="https://cista.rocks"
license=("MIT")
makedepends=("cmake")
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/felixguendling/cista/archive/v${pkgver}.tar.gz"
        "${pkgname}-${pkgver}.h::https://github.com/felixguendling/cista/releases/download/v${pkgver}/${pkgname}.h")
b2sums=("c1965f2d769253c9225be54e69264ec0e23e227498aca76c270585cbc88315b18a8802cc4d54162305042d53a21a849493d3a3d4fe533fabfc47607d19490edf"
        "195ef77a7a75653b563bef15314884d30738651e794dbe6c34410eca883ea9e6854c83bdefc93af559aa9a4e9ec1e60edc9fcacd0a1ccd83c9f17f52b6f2b14b")

build() {
  cmake -B "build/" -S "${pkgname}-${pkgver}" \
    -D CISTA_INSTALL:BOOL="ON" \
    -D CMAKE_INSTALL_PREFIX:PATH="/usr/" \
    -Wno-dev

  cmake --build "build/"
}

package() {
  DESTDIR="${pkgdir}" cmake --install "build/"

  install -D --mode=644 \
    "${pkgname}-${pkgver}.h" \
    "${pkgdir}/usr/include/${pkgname}/${pkgname}.h"

  install -D --target-directory="${pkgdir}/usr/share/licenses/${pkgname}/" \
    --mode=644 \
    "${pkgname}-${pkgver}/LICENSE"
}
