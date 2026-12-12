# Maintainer: Antonio Breno <coisasaletaorias@gmail.com>
pkgname=zstd-x64v2
pkgver=1.6.0
pkgrel=1
pkgdesc='Zstandard - Fast real-time compression algorithm (x86-64-v2)'
url='https://facebook.github.io/zstd/'
arch=(x86_64)
license=(BSD-3-Clause GPL-2.0-only)

depends=(glibc libgcc libstdc++ zlib xz lz4)
makedepends=(cmake gtest ninja)

provides=("zstd=${pkgver}" libzstd.so)
conflicts=(zstd)

source=(
  https://github.com/facebook/zstd/releases/download/v${pkgver}/zstd-${pkgver}.tar.zst{,.sig}
)
sha256sums=('2ca30d45c7a61f255e17024373f7fe75b6403b2ade6b21220c1472964d8a466a'
            'SKIP')
b2sums=('542c7e5bf48db2d2dfd62c60322acccba3f7fc338672b6b3ab9fd43fee5441b43b9b0b139c89bed7e432616915cfc79d7234473d42fd28dc8ae85ad475bba6d0'
        'SKIP')
validpgpkeys=(4EF4AC63455FC9F4545D9B7DEF8FE99528B52FFD)

prepare() {
  cd zstd-${pkgver}
  sed '/if(ZSTD_BUILD_TESTS AND NOT ZSTD_BUILD_STATIC)/,/endif()/d' \
    -i build/cmake/CMakeModules/ZstdBuild.cmake
  sed 's/libzstd_static/libzstd_shared/g' -i build/cmake/tests/CMakeLists.txt
}

build() {
  cd zstd-${pkgver}
  export CFLAGS+=" -march=x86-64-v2 -ffat-lto-objects"
  export CXXFLAGS+=" -march=x86-64-v2 -ffat-lto-objects"

  cmake -S build/cmake -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DBUILD_SHARED_LIBS=ON \
    -DZSTD_ZLIB_SUPPORT=ON \
    -DZSTD_LZMA_SUPPORT=ON \
    -DZSTD_LZ4_SUPPORT=ON \
    -DZSTD_BUILD_CONTRIB=ON \
    -DZSTD_BUILD_STATIC=OFF \
    -DZSTD_BUILD_SHARED=ON \
    -DZSTD_BUILD_TESTS=ON \
    -DZSTD_PROGRAMS_LINK_SHARED=ON
  cmake --build build
}

check() {
  cd zstd-${pkgver}
  LD_LIBRARY_PATH="$(pwd)/build/lib" ctest -VV --test-dir build
}

package() {
  cd zstd-${pkgver}
  DESTDIR="${pkgdir}" cmake --install build
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}

# vim: ts=2 sw=2 et:
