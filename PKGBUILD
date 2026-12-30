# Maintainer: Friendships6666 <tianfs6x6@gmail.com>
pkgname=stucanvas
pkgver=0.3.0
pkgrel=1
pkgdesc="C++26 (GCC 16+ -freflection) Linux NVIDIA (CUDA/OptiX) creative coding, CAD/CGAL/OpenVDB modeling, Shadow UI, Storm multiphysics & Vortex SDK"
arch=('x86_64')
url="https://stucanvas.org"
license=('GPL-3.0-or-later')
conflicts=('stucanvas-bin')
depends=(
    'gcc>=16'
    'cuda'
    'cmake>=4.0'
    'ninja'
    'mold'
    'python'
    'onetbb'
    'opencascade'
    'cgal'
    'verdict'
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
    'pkgconf'
    'rust'
    'cargo'
    'tar'
)
optdepends=(
    'openmpi: optional OpenFOAM subprocess runtime for Storm CFD'
    'noto-fonts: recommended typography rendering'
    'noto-fonts-cjk: recommended CJK typography rendering'
)
options=('!strip' '!debug' 'staticlibs')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/Friendships6666/StuCanvas/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('0c460211c2fd935688a550d3dd752ef8f0107c347e60b3977ecaa6b681d38288')

_find_optix_include() {
    local cand
    for cand in "${OPTIX_INCLUDE_DIR:-}" /opt/optix/include /usr/include/optix /usr/local/include/optix; do
        if [[ -n "$cand" && -f "${cand}/optix.h" ]]; then
            printf '%s\n' "$cand"
            return 0
        fi
    done
    return 1
}

prepare() {
    local optix_dir
    if ! optix_dir=$(_find_optix_include); then
        error "NVIDIA OptiX SDK headers (optix.h) are REQUIRED and NOT redistributed by this package."
        error "Download NVIDIA OptiX SDK 9.1+ yourself from https://developer.nvidia.com/designworks/optix/download"
        error "and run: OPTIX_INCLUDE_DIR=/path/to/optix/include makepkg -si"
        return 1
    fi

    cd "${srcdir}/StuCanvas-${pkgver}"
    if [[ ! -d third_party/vortex/.git ]]; then
        rm -rf third_party/vortex
        git clone --depth 1 https://github.com/Friendships6666/vortex.git third_party/vortex
    fi
    OPTIX_INCLUDE_DIR="${optix_dir}" ./scripts/setup_third_party.sh
}

build() {
    local optix_dir
    optix_dir=$(_find_optix_include) || return 1

    cd "${srcdir}/StuCanvas-${pkgver}"
    cmake --preset gcc-dev \
        -DSTUCANVAS_BUILD_TESTS=OFF \
        -DSTUCANVAS_USE_PREBUILT_PHYSICS=OFF \
        -DVORTEX_ENABLE_OPTIX=ON \
        -DVORTEX_REQUIRE_OPTIX=ON \
        -DVORTEX_OPTIX_INCLUDE_DIR="${optix_dir}" \
        -DVORTEX_NGX_SDK_DIR=/nonexistent
    cmake --build --preset gcc-dev --target stucanvas -j "$(nproc)"
}

package() {
    cd "${srcdir}/StuCanvas-${pkgver}"
    ./scripts/build_oci_image.sh --compiler gcc --build-dir build-gcc-dev --stage-only

    install -dm755 "${pkgdir}/opt/stucanvas"
    cp -a build-oci-stage-gcc/opt_stucanvas/. "${pkgdir}/opt/stucanvas/"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    install -dm755 "${pkgdir}/etc/profile.d"
    cat > "${pkgdir}/etc/profile.d/stucanvas.sh" <<'PROFILE'
export CMAKE_PREFIX_PATH="/opt/stucanvas${CMAKE_PREFIX_PATH:+:${CMAKE_PREFIX_PATH}}"
export PATH="/opt/stucanvas/bin:${PATH}"
PROFILE
    chmod 644 "${pkgdir}/etc/profile.d/stucanvas.sh"
}
