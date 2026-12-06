# Maintainer: Vaspyyy <lolbautz2 at gmail dot com>
pkgname=punypdf-git
_name=punypdf
pkgver=1.0.0.r34.gff00944
pkgrel=1
pkgdesc="A fast, quiet PDF, EPUB and Markdown reader"
arch=('x86_64' 'aarch64')
url="https://github.com/Vaspyyy/punypdf"
license=('AGPL-3.0-or-later')
depends=('fontconfig' 'freetype2' 'libxkbcommon' 'libxkbcommon-x11' 'libxcb' 'wayland' 'vulkan-icd-loader'
         'hicolor-icon-theme' 'gcc-libs' 'glibc')
makedepends=('cargo' 'clang' 'git' 'librsvg')
optdepends=('xdg-desktop-portal: the file picker, "Show in folder" and printing'
            'libjpeg-turbo: accelerated AVX2 JPEG decoding for scanned PDFs and manga')
provides=("$_name")
conflicts=("$_name")
options=('!lto')
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
    cd "$_name"
    local version
    version=$(grep -m1 '^version' Cargo.toml | cut -d'"' -f2)
    printf '%s.r%s.g%s' "$version" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
    cd "$_name"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$_name"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release -p punypdf
}

check() {
    cd "$_name"
    export RUSTUP_TOOLCHAIN=stable
    cargo test --frozen --release --workspace
}

package() {
    cd "$_name"
    DESTDIR="$pkgdir" PREFIX=/usr sh scripts/install.sh
}
