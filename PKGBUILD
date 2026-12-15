# Maintainer: tocic <tocic at protonmail dot ch>

pkgname=nanobench
pkgver=4.7.0
pkgrel=1
pkgdesc="Simple, fast, accurate single-header microbenchmarking functionality for C++11/14/17/20"
arch=("x86_64")
url="https://nanobench.ankerl.com"
license=("MIT")
makedepends=("cmake")
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/martinus/nanobench/archive/v${pkgver}.tar.gz")
b2sums=("2ce4beda461c9dd933fc9ff5438944d33630c382b7766b7ce00d9bed6c8f8f70f1ea5a230e15512d65aaa33d49a001863534d242ce39b07f6d1e2d4bef48391a")

build() {
  cmake -B "build/" -S "${pkgname}-${pkgver}" \
    -D NANOBENCH_BUILD_TEST:BOOL="OFF" \
    -D CMAKE_INSTALL_PREFIX:PATH="/usr/" \
    -Wno-dev

  cmake --build "build/" --target "nanobench"
}

package() {
  DESTDIR="${pkgdir}" cmake --install "build/"

  install -D --target-directory="${pkgdir}/usr/share/licenses/${pkgname}/" \
    --mode=644 \
    "${pkgname}-${pkgver}/LICENSE"
}
