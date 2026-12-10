# Maintainer: Blaadick <https://blaadick.blaadworks.org/>

pkgname=mingw-w64-spirv-headers
pkgver=1.4.363.0
pkgrel=1
pkgdesc="SPIR-V Headers (mingw-w64)"
arch=("any")
url="https://www.khronos.org/registry/spir-v/"
license=("Apache")
makedepends=("mingw-w64-cmake")
options=("!strip" "!buildflags" "staticlibs")
source=("https://github.com/KhronosGroup/SPIRV-Headers/archive/refs/tags/vulkan-sdk-${pkgver}/spirv-headers-${pkgver}.tar.gz")
sha512sums=("a07ba9e90d38069056e2ca309d439588d25495bde83bc195b391e7879c8e82c9e272e4350291c7389a19904f07aa84581668e9d40299b673ab0d3243cdc5b037")

_architectures="i686-w64-mingw32 x86_64-w64-mingw32"

build() {
    cd SPIRV-Headers-vulkan-sdk-${pkgver}
    for _arch in ${_architectures}; do
        ${_arch}-cmake -B build-${_arch} -DSPIRV_HEADERS_SKIP_EXAMPLES=ON
        make -C build-${_arch}
    done
}

package() {
    cd "${srcdir}/SPIRV-Headers-vulkan-sdk-${pkgver}"
    for _arch in ${_architectures}; do
        make -C build-${_arch} DESTDIR="${pkgdir}" install
    done
}
