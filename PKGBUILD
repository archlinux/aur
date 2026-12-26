# Maintainer: Friendships6666 <tianfs6x6@gmail.com>
pkgname=stucanvas
pkgver=0.2.0
pkgrel=1
pkgdesc="C++23 creative coding, CAD/CGAL/OpenVDB modeling, Shadow UI, Storm multiphysics, and Vulkan/Vortex rendering SDK"
arch=('x86_64')
url="https://stucanvas.org"
license=('GPL-3.0-or-later')
conflicts=('stucanvas-bin')
depends=(
    'clang'
    'cmake'
    'ninja'
    'mold'
    'onetbb'
    'opencascade'
    'cgal'
    'eigen'
    'manifold'
    'openvdb'
    'boost'
    'xxhash'
    'zstd'
    'sdl3'
    'ffmpeg'
    'cpptrace'
    'vulkan-icd-loader'
    'fontconfig'
    'freetype2'
    'expat'
    'zlib'
    'libpng'
    'icu'
    'harfbuzz'
    'libjpeg-turbo'
    'libwebp'
    'openssl'
)
makedepends=(
    'git'
    'curl'
    'python'
    'pkgconf'
    'rust'
    'cargo'
    'llvm'
    'tar'
)
optdepends=(
    'cuda: optional local NVIDIA GPU ray tracing via Vortex'
    'openmpi: optional OpenFOAM subprocess runtime for Storm CFD'
    'noto-fonts: recommended typography rendering'
    'noto-fonts-cjk: recommended CJK typography rendering'
)
options=('!strip' '!debug' 'staticlibs')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/Friendships6666/StuCanvas/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('4c6a0ca78c06b19c0c3199bcd34e298641ef81fc6100e9c729e12bf7242ef77e')

prepare() {
    cd "${srcdir}/StuCanvas-${pkgver}"
    if [[ ! -d third_party/vortex/.git ]]; then
        rm -rf third_party/vortex
        git clone --depth 1 https://github.com/Friendships6666/vortex.git third_party/vortex
    fi
    ./scripts/setup_third_party.sh
}

build() {
    cd "${srcdir}/StuCanvas-${pkgver}"
    cmake --preset clang-dev \
        -DSTUCANVAS_BUILD_TESTS=OFF \
        -DSTUCANVAS_USE_PREBUILT_PHYSICS=OFF \
        -DVORTEX_ENABLE_OPTIX=OFF
    cmake --build --preset clang-dev --target stucanvas -j "$(nproc)"
}

package() {
    cd "${srcdir}/StuCanvas-${pkgver}"
    ./scripts/build_oci_image.sh --compiler clang --build-dir build-clang-dev --stage-only

    install -dm755 "${pkgdir}/opt/stucanvas"
    cp -a build-oci-stage-clang/opt_stucanvas/. "${pkgdir}/opt/stucanvas/"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    install -dm755 "${pkgdir}/etc/profile.d"
    cat > "${pkgdir}/etc/profile.d/stucanvas.sh" <<'PROFILE'
export CMAKE_PREFIX_PATH="/opt/stucanvas${CMAKE_PREFIX_PATH:+:${CMAKE_PREFIX_PATH}}"
export PATH="/opt/stucanvas/bin:${PATH}"
PROFILE
    chmod 644 "${pkgdir}/etc/profile.d/stucanvas.sh"
}
