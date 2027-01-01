# Maintainer: Boux
pkgname=lib32-vkbasalt-overlay-git
pkgver=r724.4658ded
pkgrel=1
pkgdesc="Use ReShade shaders in Linux games, with an in-game overlay for real-time effect configuration (Vulkan layer, vkBasalt fork) (32-bit)"
arch=('x86_64')
url="https://github.com/Boux/vkBasalt_overlay"
license=('zlib')
depends=('lib32-gcc-libs' 'lib32-libx11' 'lib32-libxi' 'lib32-libxkbcommon' 'lib32-wayland' 'vkbasalt-overlay-git')
makedepends=('git' 'glslang' 'meson' 'ninja' 'spirv-headers' 'vulkan-headers' 'wayland-protocols')
source=("${pkgname}::git+https://github.com/Boux/vkBasalt_overlay.git")
sha256sums=('SKIP')

pkgver() {
    cd "$pkgname"
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
    cd "$pkgname"
    # vkbasalt-overlay-git has the layer files for both
    arch-meson build --cross-file lib32 --buildtype=release -Dwith_json=false
    ninja -C build
}

package() {
    cd "$pkgname"
    DESTDIR="$pkgdir" ninja -C build install
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
