# Maintainer: AakrishtSP <akrisht62@gmail.com>
pkgname=spirv-cross-lwpe
pkgver=1.4.370.0
pkgrel=1
_commit=a491f8d1278c97e25e91459896b7063e127e636d
pkgdesc="SPIRV-Cross patched for Wallpaper Engine shader leniency (lwpe-ng)"
arch=('x86_64')
url="https://github.com/AakrishtSP/lwpe-ng"
license=('Apache-2.0')
depends=()
makedepends=('cmake')
options=('staticlibs' '!lto')
source=("spirv-cross-${pkgver}.tar.gz::https://github.com/KhronosGroup/SPIRV-Cross/archive/refs/tags/vulkan-sdk-${pkgver}.tar.gz"
        "spirv-cross-lwpe.patch::https://raw.githubusercontent.com/AakrishtSP/lwpe-ng/${_commit}/patches/spirv-cross-lwpe.patch")
sha256sums=('b18cbcbc564ba21853e2d77956de949157cf70cf50928a7f97a5287e70494093'
            '94fe0e3e7c7b5e96e99c45f8829faf5ac0ad23b5e7397cedaf045b633a47bdd9')

prepare() {
    cd "SPIRV-Cross-vulkan-sdk-${pkgver}"
    patch -p1 < "${srcdir}/spirv-cross-lwpe.patch"
}

build() {
    cmake -S "SPIRV-Cross-vulkan-sdk-${pkgver}" -B build \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX="/opt/${pkgname}" \
        -DCMAKE_INSTALL_LIBDIR=lib \
        -DSPIRV_CROSS_STATIC=ON \
        -DSPIRV_CROSS_SHARED=OFF \
        -DSPIRV_CROSS_CLI=OFF \
        -DSPIRV_CROSS_ENABLE_TESTS=OFF \
        -DSPIRV_CROSS_ENABLE_GLSL=ON \
        -DSPIRV_CROSS_ENABLE_HLSL=OFF \
        -DSPIRV_CROSS_ENABLE_MSL=OFF \
        -DSPIRV_CROSS_ENABLE_CPP=OFF \
        -DSPIRV_CROSS_ENABLE_REFLECT=OFF \
        -DSPIRV_CROSS_ENABLE_C_API=OFF \
        -DSPIRV_CROSS_ENABLE_UTIL=OFF \
        -DSPIRV_CROSS_FORCE_PIC=ON \
        -Wno-dev
    cmake --build build -j"$(nproc)"
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -Dm644 "SPIRV-Cross-vulkan-sdk-${pkgver}/LICENSE" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
