# Maintainer: guglovich <guglovich164@gmail.com>
# Created with assistance from DeepSeek V4.1 Flash.
pkgname=lib32-vkbasalt-overlay
pkgver=0.6.0
pkgrel=1
pkgdesc="Vulkan post-processing layer with in-game ImGui overlay (32-bit library)"
arch=('x86_64')
url="https://github.com/Boux/vkBasalt_overlay"
license=('Zlib')
depends=('vkbasalt-overlay' 'lib32-gcc-libs' 'lib32-libx11' 'lib32-libxi' 'lib32-wayland' 'lib32-libxkbcommon')
makedepends=('meson' 'ninja' 'glslang' 'lib32-glibc' 'spirv-headers' 'vulkan-headers')
options=('!libtool')

# JSON манифест слоя ставится пакетом vkbasalt-overlay (как у официальных
# vkbasalt + lib32-vkbasalt): lib32- пакет содержит только 32-битную библиотеку.

source=("${pkgname}-${pkgver}.tar.gz::https://github.com/Boux/vkBasalt_overlay/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('7e47efc29ae76823491f6c20a098fcadd69834db11d4bf8c8320033b65abfdd9')

build() {
    cd "vkBasalt_overlay-${pkgver}"

    CFLAGS+=" -m32" \
    CXXFLAGS+=" -m32" \
    LDFLAGS+=" -m32" \
    PKG_CONFIG_PATH="/usr/lib32/pkgconfig" \
    arch-meson \
        --buildtype=release \
        --libdir=lib32 \
        -Dwith_json=false \
        build
    ninja -C build
}

package() {
    cd "vkBasalt_overlay-${pkgver}"

    DESTDIR="$pkgdir" ninja -C build install

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}