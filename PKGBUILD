# Maintainer: Friendships6666 <tianfs6x6@gmail.com>
pkgname=stucanvas-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="C++23 creative coding, CAD/CGAL/OpenVDB modeling, Shadow UI, Storm multiphysics, and Vulkan/Vortex rendering SDK (no proprietary NVIDIA SDK bundled)"
arch=('x86_64')
url="https://stucanvas.org"
license=('GPL-3.0-or-later')
provides=('stucanvas')
conflicts=('stucanvas')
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
optdepends=(
    'cuda: optional local NVIDIA GPU ray tracing via Vortex'
    'openmpi: optional OpenFOAM subprocess runtime for Storm CFD'
    'noto-fonts: recommended typography rendering'
    'noto-fonts-cjk: recommended CJK typography rendering'
)
options=('!strip' '!debug' 'staticlibs')
noextract=("stucanvas-${pkgver}-linux-x86_64.tar.zst")
source=("https://github.com/Friendships6666/StuCanvas/releases/download/v${pkgver}/stucanvas-${pkgver}-linux-x86_64.tar.zst")
sha256sums=('7aad2ed21e36cfe00001644bbcd3a90a3ae4f8fa581754c6a50a8db341a11b01')

package() {
    install -dm755 "${pkgdir}/opt/stucanvas"
    tar --zstd -xf "${srcdir}/stucanvas-${pkgver}-linux-x86_64.tar.zst" -C "${pkgdir}/opt/stucanvas"

    install -Dm644 "${pkgdir}/opt/stucanvas/share/licenses/stucanvas/LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    install -dm755 "${pkgdir}/etc/profile.d"
    cat > "${pkgdir}/etc/profile.d/stucanvas.sh" <<'PROFILE'
export CMAKE_PREFIX_PATH="/opt/stucanvas${CMAKE_PREFIX_PATH:+:${CMAKE_PREFIX_PATH}}"
export PATH="/opt/stucanvas/bin:${PATH}"
PROFILE
    chmod 644 "${pkgdir}/etc/profile.d/stucanvas.sh"
}
