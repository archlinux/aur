# Maintainer: asyync1024 <asyync1024 at proton dot me>
# Contributor: Alexandre Demers <alexandre.f.demers@gmail.com>

_setPrefix="/usr"
_setLibdir="lib32"
_setFullLibdir="${_setPrefix}/${_setLibdir}"
_pkgbasename=glslang

pkgname=lib32-$_pkgbasename
pkgver=1.4.370.0
pkgrel=1
epoch=1
pkgdesc='OpenGL and OpenGL ES shader front end and validator (32bit)'
arch=('x86_64')
url='https://github.com/KhronosGroup/glslang'
license=('BSD-3-Clause')
depends=(
  "$_pkgbasename>=$pkgver"
  'lib32-glibc'
  'libgcc'
  'libstdc++'
  'lib32-spirv-tools'
)
makedepends=(
  'cmake'
  'git'
  'ninja'
  'python'
  'spirv-headers'
)
options=('staticlibs')
source=("git+${url}.git#tag=vulkan-sdk-${pkgver}")
sha256sums=('d7655e597d343d281b4cdadb81dcf84b394e43f0e53073affc98a40bc2c1e00c')

prepare() {
  echo "Patching if needed"
  cd "${_pkgbasename}"
}

build() {
  export CCFLAGS="-m32"
  export CXXFLAGS="-m32"
  export PKG_CONFIG_PATH="/usr/lib32/pkgconfig"

  cd "${_pkgbasename}"
  # we need fat LTO objects to not break consumers during linking
  export CXXFLAGS+=" -ffat-lto-objects"
  cmake \
    -Bbuild-static \
    -G Ninja \
    -DCMAKE_INSTALL_PREFIX="/usr" \
    -DCMAKE_INSTALL_LIBDIR="lib32" \
    -DCMAKE_BUILD_TYPE="None" \
    -DCMAKE_CXX_FLAGS:STRING=-m32 \
    -DALLOW_EXTERNAL_SPIRV_TOOLS="ON" \
    -DBUILD_SHARED_LIBS="OFF"
  cmake --build build-static

  cmake \
    -Bbuild-shared \
    -G Ninja \
    -DCMAKE_INSTALL_PREFIX="/usr" \
    -DCMAKE_INSTALL_LIBDIR="lib32" \
    -DCMAKE_BUILD_TYPE="None" \
    -DCMAKE_CXX_FLAGS:STRING=-m32 \
    -DALLOW_EXTERNAL_SPIRV_TOOLS="ON" \
    -DBUILD_SHARED_LIBS="ON" \
    -DGLSLANG_TESTS="OFF"
  cmake --build build-shared
}

check() {
  cd "${_pkgbasename}"

#  ninja -Cbuild-shared test
}

package() {
  cd "${_pkgbasename}"

  DESTDIR="${pkgdir}" cmake --install build-static
  DESTDIR="${pkgdir}" cmake --install build-shared

  cd "${pkgdir}/usr/lib32/"
  for lib in *.so; do
    ln -sf "${lib}" "${lib}.0"
  done

  for i in "${pkgdir}/usr/bin/"*; do
    mv "$i" "$i"32
  done

  rm -rf "${pkgdir}"/usr/{include,share}
}

# vim: ts=2 sw=2 et:
