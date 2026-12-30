# Maintainer: Clemens Brunner <clemens.brunner@gmail.com>

pkgname=mathgui
pkgver=0.1.0
pkgrel=1
pkgdesc="Worksheet calculator for engineering and science"
arch=('x86_64' 'aarch64')
url="https://github.com/cbrnr/mathgui"
# The fonts it embeds are under the OFL.
license=('BSD-3-Clause' 'OFL-1.1')
# Loaded at run time rather than linked: Vulkan for wgpu, the window system for winit, the
# desktop portal for file dialogs.
depends=('libgcc' 'glibc' 'hicolor-icon-theme' 'libxkbcommon' 'vulkan-icd-loader'
         'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'xdg-desktop-portal')
makedepends=('cargo')
optdepends=('vulkan-driver: GPU rendering (mesa or the vendor driver provide one)')
# makepkg's LTO compiles C dependencies (ring's) to GCC bitcode, which rust-lld, Rust's linker
# on x86_64 Linux since 1.90, can't read: the link then misses their symbols.
options=('!lto')
# ${pkgver} with braces: the updater then bumps pkgver= and leaves the URL as it is.
source=("$pkgname-$pkgver.tar.gz::https://github.com/cbrnr/mathgui/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('abd1fa8a062f2728e83dd37895704b5d40fa0a160c7be09eaa79338ccb50bf9d')

prepare() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release -p mathgui
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 target/release/mathgui "$pkgdir/usr/bin/mathgui"
    install -Dm644 packaging/linux/mathgui.desktop "$pkgdir/usr/share/applications/mathgui.desktop"
    install -Dm644 packaging/linux/mathgui.xml "$pkgdir/usr/share/mime/packages/mathgui.xml"
    for size in 16 24 32 48 64 128 256 512; do
        install -Dm644 "crates/mathgui/assets/png/mathgui-$size.png" \
            "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/mathgui.png"
    done
    install -Dm644 crates/mathgui/assets/mathgui.svg \
        "$pkgdir/usr/share/icons/hicolor/scalable/apps/mathgui.svg"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 crates/mathgui-layout/assets/STIXTwo-OFL.txt \
        "$pkgdir/usr/share/licenses/$pkgname/STIXTwo-OFL.txt"
}
