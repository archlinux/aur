# Maintainer: AakrishtSP <akrisht62@gmail.com>
pkgname=glslang-lwpe
pkgver=1.4.370.0
pkgrel=1
_commit=a491f8d1278c97e25e91459896b7063e127e636d
pkgdesc="glslang patched for Wallpaper Engine shader leniency (lwpe-ng)"
arch=('x86_64')
url="https://github.com/AakrishtSP/lwpe-ng"
license=('BSD-3-Clause')
depends=()
makedepends=('cmake')
options=('staticlibs' '!lto')
source=("glslang-${pkgver}.tar.gz::https://github.com/KhronosGroup/glslang/archive/refs/tags/vulkan-sdk-${pkgver}.tar.gz"
        "glslang-lwpe.patch::https://raw.githubusercontent.com/AakrishtSP/lwpe-ng/${_commit}/patches/glslang-lwpe.patch")
sha256sums=('c0e4fff6c3399ef024b01c26153763e31ac82306709c5fb02da43f37407d1e4c'
            'a660d96e4942a9dc0d27949d43145d23335ba2948f121edc6c718f30256bfe54')

prepare() {
    cd "glslang-vulkan-sdk-${pkgver}"
    patch -p1 < "${srcdir}/glslang-lwpe.patch"
}

build() {
    cmake -S "glslang-vulkan-sdk-${pkgver}" -B build \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX="/opt/${pkgname}" \
        -DCMAKE_INSTALL_LIBDIR=lib \
        -DBUILD_SHARED_LIBS=OFF \
        -DENABLE_OPT=OFF \
        -DENABLE_GLSLANG_BINARIES=OFF \
        -DGLSLANG_TESTS=OFF \
        -DGLSLANG_ENABLE_INSTALL=ON \
        -Wno-dev
    cmake --build build -j"$(nproc)"
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -Dm644 "glslang-vulkan-sdk-${pkgver}/LICENSE.txt" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
