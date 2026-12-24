# Maintainer: Friendships6666 <tianfs6x6@gmail.com>
pkgname=stucanvas
pkgver=0.1.0
pkgrel=1
pkgdesc="C++23 creative coding, CAD/CGAL/OpenVDB modeling, physics, and Vulkan/Vortex rendering SDK"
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
)
optdepends=(
    'cuda: optional local NVIDIA GPU ray tracing via Vortex'
    'noto-fonts: recommended typography rendering'
    'noto-fonts-cjk: recommended CJK typography rendering'
)
options=('!strip' '!debug' 'staticlibs')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/Friendships6666/StuCanvas/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('b131c69986069c03277c4bd7fd7dbef71ed38f89cdae58d64cc16c4340cd3a1c')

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
        -DSTUCANVAS_USE_PREBUILT_PHYSICS=OFF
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
