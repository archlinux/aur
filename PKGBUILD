# Maintainer: guglovich <guglovich164@gmail.com>
# Created with assistance from DeepSeek V4.1 Flash.
pkgname=vkbasalt-overlay
pkgver=0.6.0
pkgrel=1
pkgdesc="Vulkan post-processing layer with in-game ImGui overlay"
arch=('x86_64')
url="https://github.com/Boux/vkBasalt_overlay"
license=('Zlib')
depends=('gcc-libs' 'libx11' 'libxi' 'wayland' 'libxkbcommon')
makedepends=('meson' 'ninja' 'glslang' 'spirv-headers' 'vulkan-headers')
optdepends=('lib32-vkbasalt-overlay: 32-bit library for native 32-bit Vulkan apps')
options=('!libtool')

source=("${pkgname}-${pkgver}.tar.gz::https://github.com/Boux/vkBasalt_overlay/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('7e47efc29ae76823491f6c20a098fcadd69834db11d4bf8c8320033b65abfdd9')

build() {
    cd "vkBasalt_overlay-${pkgver}"

    arch-meson --buildtype=release build
    ninja -C build
}

package() {
    cd "vkBasalt_overlay-${pkgver}"

    DESTDIR="$pkgdir" ninja -C build install

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
