# Maintainer: asm0dey <pavel.finkelshtein@gmail.com>

pkgname=inkline-git
_pkgname=inkline
pkgver=0.3.1.r9.gc883e92
pkgrel=1
pkgdesc='Native Markdown editor that shows your text formatted as you write'
arch=('x86_64')
url='https://github.com/asm0dey/inkline'
# OFL-1.1 covers the IBM Plex fonts embedded in the binary.
license=('MIT AND OFL-1.1')
# Everything after hicolor-icon-theme is loaded with dlopen, so namcap reports it as unneeded.
depends=('glibc' 'libgcc' 'hicolor-icon-theme' 'fontconfig' 'libglvnd' 'libx11' 'libxcb' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'wayland')
makedepends=('cargo' 'git')
optdepends=('xdg-desktop-portal: file dialogs'
            'zenity: file dialogs without a desktop portal')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
# makepkg's -flto would turn aws-lc-sys's C code into GCC-LTO objects, which rustc's linker may not accept.
options=('!lto')
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
    cd "$_pkgname"
    git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
    cd "$_pkgname"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
    cd "$_pkgname"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

check() {
    cd "$_pkgname"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen --release
}

package() {
    cd "$_pkgname"
    install -Dm755 target/release/inkline "$pkgdir/usr/bin/inkline"
    install -Dm644 assets/linux/inkline.desktop "$pkgdir/usr/share/applications/inkline.desktop"
    install -Dm644 assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/inkline.svg"
    install -Dm644 assets/icon.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/inkline.png"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 assets/IBMPlexMono-OFL.txt "$pkgdir/usr/share/licenses/$pkgname/IBMPlexMono-OFL.txt"
}
