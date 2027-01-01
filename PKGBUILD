# Maintainer: Boux
pkgname=vkbasalt-overlay-git
pkgver=r724.4658ded
pkgrel=1
pkgdesc="Use ReShade shaders in Linux games, with an in-game overlay for real-time effect configuration (Vulkan layer, vkBasalt fork)"
arch=('x86_64')
url="https://github.com/Boux/vkBasalt_overlay"
license=('zlib')
depends=('libgcc' 'libstdc++' 'libx11' 'libxi' 'libxkbcommon' 'wayland')
makedepends=('git' 'glslang' 'meson' 'ninja' 'spirv-headers' 'vulkan-headers' 'wayland-protocols')
optdepends=('reshade-shaders-git')
source=("${pkgname}::git+https://github.com/Boux/vkBasalt_overlay.git")
sha256sums=('SKIP')

pkgver() {
    cd "$pkgname"
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
    cd "$pkgname"
    arch-meson build --buildtype=release
    ninja -C build
}

package() {
    cd "$pkgname"
    DESTDIR="$pkgdir" ninja -C build install
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
