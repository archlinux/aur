# Maintainer: n0yd <deehark87 at gmail dot com>
pkgname=gt4-revisited-git
pkgver=0.1.2.r2.g1f74d9e
pkgrel=1
pkgdesc='Native reimplementation of Gran Turismo 4 using your own disc image (Git version)'
arch=('x86_64')
url='https://github.com/matt-pulsipher/GT4-revisited'
license=('MIT')
depends=('glibc' 'gcc-libs' 'sdl3>=3.4' 'zlib' 'hicolor-icon-theme')
makedepends=('git' 'cmake' 'ninja')
optdepends=('vulkan-icd-loader: Vulkan renderer support'
            'vulkan-driver: Vulkan graphics driver'
            'libglvnd: OpenGL ES renderer support'
            'mesa: OpenGL ES drivers for Mesa-supported GPUs')
provides=("gt4-revisited=${pkgver}")
conflicts=('gt4-revisited' 'gt4-revisited-bin')
source=("git+${url}.git"
        'git+https://github.com/matt-pulsipher/GT3-revisited.git'
        'git+https://github.com/rtissera/libchdr.git#tag=v0.3.0')
sha256sums=('SKIP' 'SKIP' 'SKIP')

pkgver() {
  cd "${srcdir}/GT4-revisited"
  git describe --long --tags --match 'v[0-9]*' --abbrev=7 |
    sed 's/^v//;s/-/.r/;s/-g/.g/;s/-/./g'
}

prepare() {
  cd "${srcdir}/GT4-revisited"
  git submodule init
  git config submodule.engine/gt3r.url "${srcdir}/GT3-revisited"
  git -c protocol.file.allow=always submodule update --init
}

build() {
  cmake -S "${srcdir}/GT4-revisited" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DGT4R_BUILD_TESTS=OFF \
    -DGT4R_BUILD_TOOLS=ON \
    -DGT3R_FETCH_SDL=OFF \
    -DFETCHCONTENT_FULLY_DISCONNECTED=ON \
    -DFETCHCONTENT_SOURCE_DIR_LIBCHDR="${srcdir}/libchdr"
  cmake --build build --target gt4r gt4tool
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
  install -Dm644 "${srcdir}/GT4-revisited/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
