# Maintainer: Alen <keri.alen@gmail.com>

pkgname=rterm-git
_pkgname=rterm
pkgver=0.6.2.r0.g27f9339
pkgrel=1
pkgdesc="Fast terminal emulator for Wayland and X11 with tabs, split panes, search and a dropdown mode (Rust + Slint) (latest main)"
arch=('x86_64' 'aarch64')
url="https://github.com/Kosava/rTerm"
license=('GPL-3.0-or-later')
provides=("rterm=${pkgver%%.r*}")
conflicts=('rterm')
depends=(
    'gcc-libs' 'glibc'
    'fontconfig' 'freetype2'
    'libglvnd'                              # OpenGL for the Slint renderer
    'wayland' 'libxkbcommon'                # Wayland
    'libx11' 'libxcursor' 'libxrandr' 'libxi' 'libxkbcommon-x11'  # X11
)
makedepends=('cargo' 'git')
optdepends=('ttf-jetbrains-mono: recommended font'
            'xdg-utils: opening links with Ctrl+click')
options=('!lto' '!debug')
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
    cd "$_pkgname"
    # v0.6.2-12-gabc1234 → 0.6.2.r12.gabc1234; without tags: <Cargo version>.r<commits>.g<hash>
    git describe --long --tags --abbrev=7 --match 'v*' 2>/dev/null | sed 's/^v//; s/\([^-]*-g\)/r\1/; s/-/./g' ||
        printf '%s.r%s.g%s' "$(grep -Po '^version\s*=\s*"\K[^"]+' Cargo.toml | head -1)" \
            "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
    cd "$_pkgname"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
    cd "$_pkgname"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

check() {
    cd "$_pkgname"
    target/release/rterm --version
}

package() {
    cd "$_pkgname"
    install -Dm755 target/release/rterm "$pkgdir/usr/bin/rterm"
    install -Dm644 assets/rterm.desktop "$pkgdir/usr/share/applications/rterm.desktop"
    install -Dm644 assets/rterm.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/rterm.svg"
    install -Dm644 -t "$pkgdir/usr/share/doc/rterm" README.md README.sr.md
}
