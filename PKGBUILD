# Maintainer: Alen <keri.alen@gmail.com>

pkgname=rterm
pkgver=0.6.2
pkgrel=1
pkgdesc="Fast terminal emulator for Wayland and X11 with tabs, split panes, search and a dropdown mode (Rust + Slint)"
arch=('x86_64' 'aarch64')
url="https://github.com/Kosava/rTerm"
license=('GPL-3.0-or-later')
depends=(
    'gcc-libs' 'glibc'
    'fontconfig' 'freetype2'
    'libglvnd'                              # OpenGL for the Slint renderer
    'wayland' 'libxkbcommon'                # Wayland
    'libx11' 'libxcursor' 'libxrandr' 'libxi' 'libxkbcommon-x11'  # X11
)
makedepends=('cargo')
optdepends=('ttf-jetbrains-mono: recommended font'
            'xdg-utils: opening links with Ctrl+click')
options=('!lto' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
# For a new tag: `updpkgsums && makepkg --printsrcinfo > .SRCINFO`
sha256sums=('77a1302fcaa98803324e7ede80e2bb472107c18d0060cd8e34d8f90483079782')

_dir() { echo "$srcdir"/[Rr][Tt]erm-"$pkgver"; }   # GitHub names it rTerm-<version>

prepare() {
    cd "$(_dir)"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
    cd "$(_dir)"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

check() {
    cd "$(_dir)"
    target/release/rterm --version
}

package() {
    cd "$(_dir)"
    install -Dm755 target/release/rterm "$pkgdir/usr/bin/rterm"
    install -Dm644 assets/rterm.desktop "$pkgdir/usr/share/applications/rterm.desktop"
    install -Dm644 assets/rterm.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/rterm.svg"
    install -Dm644 -t "$pkgdir/usr/share/doc/rterm" README.md README.sr.md
}
