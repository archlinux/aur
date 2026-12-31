# Maintainer: Daniel Bermond <dbermond@archlinux.org>

pkgname=libva-vulkan-driver-git
pkgver=r819.gea8f77c
pkgrel=1
pkgdesc='VA-API driver on Vulkan Video (git version)'
arch=('x86_64')
url='https://github.com/nvpro-samples/vk_video_samples/tree/vaapi-vulkan_drv_video/vk_video_vaapi/'
license=('Apache-2.0')
depends=(
    'glibc'
    'glslang'
    'libgcc'
    'libstdc++'
    'vulkan-icd-loader')
makedepends=(
    'cmake'
    'git'
    'libva'
    'python'
    'vulkan-headers')
source=('git+https://github.com/nvpro-samples/vk_video_samples#branch=vaapi-vulkan_drv_video')
sha256sums=('SKIP')

pkgver() {
    ( set -o pipefail
        git -C vk_video_samples describe --tags --long --abbrev='7' 2>/dev/null | sed 's/\([^-]*-g\)/r\1/;s/-/./g;s/^v//' ||
        printf 'r%s.g%s' "$(git -C vk_video_samples rev-list --count HEAD)" "$(git -C vk_video_samples rev-parse --short='7' HEAD)"
    )
}

build() {
    export CFLAGS+=' -DNDEBUG -ffat-lto-objects'
    export CXXFLAGS+=' -DNDEBUG -ffat-lto-objects'
    cmake -B build -S vk_video_samples \
        -G 'Unix Makefiles' \
        -DBUILD_TESTS:BOOL='OFF' \
        -DBUILD_VAAPI_DRIVER:BOOL='ON' \
        -DCMAKE_BUILD_TYPE:STRING='None' \
        -DCMAKE_INSTALL_PREFIX:PATH='/usr' \
        -DCMAKE_SKIP_RPATH:BOOL='YES' \
        -DFETCHCONTENT_SOURCE_DIR_VULKAN-HEADERS:STRING='/usr' \
        -DVKVA_DRIVER_ONLY:BOOL='ON' \
        -Wno-author
    cmake --build build
}

check() {
    ctest --test-dir build --output-on-failure
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
