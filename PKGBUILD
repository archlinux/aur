# Maintainer: Blaadick <https://blaadick.blaadworks.org/>

pkgname=mingw-w64-spirv-tools
pkgver=1.4.363.0
pkgrel=1
pkgdesc="API and commands for processing SPIR-V modules (mingw-w64)"
arch=("any")
url="https://github.com/KhronosGroup/SPIRV-Tools"
license=("Apache")
depends=("mingw-w64-crt")
makedepends=("mingw-w64-cmake" "mingw-w64-spirv-headers>=$pkgver" "git" "make" "python")
options=("!strip" "!buildflags" "staticlibs")
source=("https://github.com/KhronosGroup/SPIRV-Tools/archive/refs/tags/vulkan-sdk-${pkgver}.tar.gz")
sha512sums=("8237e02f950736ef8cff7a2cfaa4800f8beaf10e171624da02f0e73193da302afbba107e6d1840dbacebe81d1aeb0f22a69a20d504cd01371cc7302f83395ec0")

_architectures="i686-w64-mingw32 x86_64-w64-mingw32"

build() {
    cd SPIRV-Tools-vulkan-sdk-${pkgver}
    for _arch in ${_architectures}; do
        ${_arch}-cmake \
        -DCMAKE_BUILD_TYPE=Release \
        -DSPIRV_SKIP_EXECUTABLES=ON \
        -DSPIRV_SKIP_TESTS=ON \
        -DSPIRV_WERROR=OFF \
        -DSPIRV-Headers_SOURCE_DIR=/usr/${_arch} \
        -B build-${_arch} -S .
        make -C build-${_arch}
    done
}

package() {
    for _arch in ${_architectures}; do
        cd "${srcdir}/SPIRV-Tools-vulkan-sdk-${pkgver}/build-${_arch}"
        make DESTDIR="${pkgdir}" install
        ${_arch}-strip -g "${pkgdir}"/usr/${_arch}/lib/*.a
        ${_arch}-strip --strip-unneeded "${pkgdir}"/usr/${_arch}/bin/*.dll
    done
}
