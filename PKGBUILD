# Maintainer: Blaadick <https://blaadick.blaadworks.org/>

pkgname=mingw-w64-cfitsio
pkgver=4.7.0
pkgrel=1
pkgdesc="A library of C and Fortran subroutines for reading and writing data files in FITS (Flexible Image Transport System) data format (mingw-w64)"
arch=("any")
url="https://heasarc.gsfc.nasa.gov/fitsio/"
license=("custom")
makedepends=("mingw-w64-cmake")
depends=("mingw-w64-zlib")
options=("!strip" "!buildflags" "staticlibs")
source=("cfitsio-$pkgver.tar.gz::https://github.com/HEASARC/cfitsio/archive/refs/tags/cfitsio-$pkgver.tar.gz")
sha512sums=("8892efb8d248adb4882084da99aad9e0d2a58b393b16d74953f7eb2c219f285230276cbe99c3aa5a845e675c9901bdc81c90f3a667d58dc0416de8f730b9f12a")

_architectures="i686-w64-mingw32 x86_64-w64-mingw32"

build() {
    cd cfitsio-cfitsio-${pkgver}

    for _arch in ${_architectures}; do
        mkdir -p build-${_arch} && pushd build-${_arch}
        ${_arch}-cmake -DUSE_CURL=OFF ..
        make
        popd
    done
}

package() {
    for _arch in ${_architectures}; do
        cd "$srcdir/cfitsio-cfitsio-$pkgver/build-${_arch}"
        make DESTDIR="${pkgdir}" install
        ${_arch}-strip --strip-unneeded "$pkgdir"/usr/${_arch}/bin/*.dll
        ${_arch}-strip -g "$pkgdir"/usr/${_arch}/lib/*.a
    done
}
