# Maintainer: asm0dey <pavel.finkelshtein@gmail.com>

pkgname=inkline
pkgver=0.4.0
pkgrel=1
pkgdesc='Native Markdown editor that shows your text formatted as you write'
arch=('x86_64')
url='https://github.com/asm0dey/inkline'
# OFL-1.1 covers the IBM Plex fonts embedded in the binary.
license=('MIT AND OFL-1.1')
# Everything after hicolor-icon-theme is loaded with dlopen, so namcap reports it as unneeded.
depends=('glibc' 'libgcc' 'hicolor-icon-theme' 'fontconfig' 'libglvnd' 'libx11' 'libxcb' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'wayland')
makedepends=('cargo')
optdepends=('xdg-desktop-portal: file dialogs'
    'zenity: file dialogs without a desktop portal')
# makepkg's -flto would turn aws-lc-sys's C code into GCC-LTO objects, which rustc's linker may not accept.
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('0e8cdaba604ace75bf2703eb764d8fc55d4243c41a3cf22d795788e2df1a0d9f')

prepare() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

check() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen --release
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 target/release/inkline "$pkgdir/usr/bin/inkline"
    install -Dm644 assets/linux/inkline.desktop "$pkgdir/usr/share/applications/inkline.desktop"
    install -Dm644 assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/inkline.svg"
    install -Dm644 assets/icon.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/inkline.png"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 assets/IBMPlexMono-OFL.txt "$pkgdir/usr/share/licenses/$pkgname/IBMPlexMono-OFL.txt"
}
