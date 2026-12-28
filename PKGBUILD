# Maintainer: futpib <futpib@gmail.com>

pkgname=clipcat-git
pkgver=0.32.0.r2064.g6c3dcd0
pkgrel=1
pkgdesc='Clipboard manager for X11 and Wayland with command-line and graphical clients'
arch=('x86_64')
url='https://github.com/xrelkd/clipcat'
license=('GPL-3.0-only')
# The GUI loads its X11, Wayland and OpenGL backends at runtime.
depends=(
    'dbus' 'fontconfig' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libglvnd' 'libx11' 'libxcb'
    'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'libxrandr' 'wayland'
)
makedepends=('cargo' 'git' 'protobuf')
checkdepends=('xorg-server-xvfb' 'xorg-xauth')
optdepends=(
    'dmenu: external finder for clipcat-menu'
    'fuzzel: external finder for clipcat-menu'
    'fzf: external finder for clipcat-menu'
    'rofi: external finder for clipcat-menu'
    'skim: external finder for clipcat-menu'
)
provides=("clipcat=$pkgver")
conflicts=('clipcat')
source=("git+$url.git#branch=develop")
sha256sums=('SKIP')

export RUSTUP_TOOLCHAIN=stable
export CARGO_TARGET_DIR=target

pkgver() {
    cd "$srcdir/clipcat" || return
    # Upstream tags release merges on main, which are not ancestors of develop.
    local version
    version=$(sed -n 's/^version *= *"\([^"]*\)".*/\1/p' Cargo.toml)
    printf '%s.r%s.g%s' "$version" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
    cd "$srcdir/clipcat" || return
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
    cd "$srcdir/clipcat" || return
    CFLAGS+=' -ffat-lto-objects'
    CXXFLAGS+=' -ffat-lto-objects'
    cargo build --frozen --release --workspace --bins
}

check() {
    cd "$srcdir/clipcat" || return
    # Keep clipboard tests off the builder's desktop.
    install -dm700 "$srcdir/runtime"
    env -u WAYLAND_DISPLAY XDG_RUNTIME_DIR="$srcdir/runtime" RUST_TEST_THREADS=1 \
        dbus-run-session -- xvfb-run -a cargo test --frozen --release --workspace
}

package() {
    cd "$srcdir/clipcat" || return
    local cmd
    install -dm755 "$pkgdir"/usr/share/{bash-completion/completions,fish/vendor_completions.d,nushell/vendor/autoload,zsh/site-functions}
    for cmd in clipcatd clipcatctl clipcat-menu clipcat-notify clipcat-gui; do
        install -Dm755 "target/release/$cmd" -t "$pkgdir/usr/bin"
        "target/release/$cmd" completions bash > "$pkgdir/usr/share/bash-completion/completions/$cmd"
        "target/release/$cmd" completions fish > "$pkgdir/usr/share/fish/vendor_completions.d/$cmd.fish"
        "target/release/$cmd" completions nushell > "$pkgdir/usr/share/nushell/vendor/autoload/$cmd.nu"
        "target/release/$cmd" completions zsh > "$pkgdir/usr/share/zsh/site-functions/_$cmd"
    done
    install -Dm644 assets/desktop/clipcat-gui.desktop -t "$pkgdir/usr/share/applications"
    cp -r assets/icons "$pkgdir/usr/share/"
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/clipcat"
    cp -r docs "$pkgdir/usr/share/doc/clipcat/"
    install -Dm644 assets/logo/clipcat.png -t "$pkgdir/usr/share/doc/clipcat/assets/logo"
}
