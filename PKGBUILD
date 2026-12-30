# Maintainer: Gijs Vermeulen <gijsvrm at gmail dot com>
# Contributor: Alexandre Demers <alexandre.f.demers@gmail.com>
# Contributor: Levente Polyak <anthraxx[at]archlinux[dot]org>
# Contributor: Robin Candau <antiz@archlinux.org>
# Contributor: Daniel M. Capella <polycitizen@gmail.com>
# Contributor: Bin Jin <bjin@ctrl-d.org>

_pkgname=shaderc
pkgname=lib32-shaderc
pkgver=2026.5
pkgrel=1
pkgdesc='Collection of tools, libraries and tests for shader compilation (32-bit)'
url='https://github.com/google/shaderc'
arch=('x86_64')
license=('Apache-2.0')
depends=("${_pkgname}>=${pkgver}" 'lib32-gcc-libs' 'lib32-glibc' 'lib32-glslang' 'lib32-spirv-tools')
makedepends=('cmake' 'ninja' 'python' 'spirv-headers')
provides=('libshaderc_shared.so')
source=(https://github.com/google/shaderc/archive/v${pkgver}/${_pkgname}-${pkgver}.tar.gz)
sha512sums=('e6b25ec313ab05a349a6f300d1b49300f791d046eba80ec5b94898f3a99d7426d6e239769bf91e00af9f40e93bef7c5654d1014799c2bffc03de099f24a00da2')
b2sums=('791bf6bbe90d4421b190a377ab9cd96efafe38a7cc2dd688d0b613dfb6a63b1cec992d4dfd438c1bb2a2980c4e03e96fe198d1cbe1d3ca628b3ae468edfbfc42')

prepare() {
  cd ${_pkgname}-${pkgver}

  # de-vendor libs and disable git versioning
  sed '/examples/d;/third_party/d' -i CMakeLists.txt
  sed '/build-version/d' -i glslc/CMakeLists.txt
  cat <<- EOF > glslc/src/build-version.inc
"${pkgver}\\n"
"$(pacman -Q lib32-spirv-tools|cut -d \  -f 2|sed 's/-.*//')\\n"
"$(pacman -Q lib32-glslang|cut -d \  -f 2|sed 's/-.*//')\\n"
EOF
}

build() {
  export CC='gcc -m32'
  export CXX='g++ -m32'
  export PKG_CONFIG=i686-pc-linux-gnu-pkg-config

  cd ${_pkgname}-${pkgver}
  cmake \
    -B build \
    -GNinja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib32 \
    -DCMAKE_CXX_FLAGS="$CXXFLAGS -ffat-lto-objects" \
    -DSHADERC_SKIP_TESTS=ON \
    -DPYTHON_EXECUTABLE=python \
    -Dglslang_SOURCE_DIR=/usr/include/glslang
  ninja -C build
}

check() {
  cd ${_pkgname}-${pkgver}
  ninja -C build test
}

package() {
  cd ${_pkgname}-${pkgver}
  DESTDIR="${pkgdir}" ninja -C build install
  mv "${pkgdir}"/usr/bin/glslc{,-32}
  rm -r "${pkgdir}/usr/include"

  # Remove unused shaderc_static.pc
  rm "${pkgdir}/usr/lib32/pkgconfig/shaderc_static.pc"
}

# vim: ts=2 sw=2 et:
