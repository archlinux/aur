# Maintainer: Liquiqe <Liquiqe@ya.ru>

pkgname=soku
pkgver=0.2.0
pkgrel=1
pkgdesc="Multi-connection download accelerator and two-stage TUI wrapper for paru on Arch Linux"
arch=('x86_64' 'aarch64')
url="https://github.com/lqsaf/soku"
license=('MIT')
depends=('paru' 'pacman' 'sudo' 'openssl' 'gcc-libs')
makedepends=('cargo' 'pkgconf' 'git')
optdepends=(
    'wl-clipboard: clipboard copy support on Wayland'
    'xclip: clipboard copy support on X11'
    'xsel: clipboard copy support on X11'
    'ttf-fira-code: Fira Code progress bar and spinner glyphs'
)
options=('!lto')
source=("$pkgname::git+$url.git#tag=v$pkgver?signed")
sha256sums=('SKIP')
validpgpkeys=('F7104BA2CF470F43F72F9127AD79A337CCCA0529')

prepare() {
    cd "$pkgname"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$pkgname"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release --all-features
}

check() {
    cd "$pkgname"
    export RUSTUP_TOOLCHAIN=stable
    cargo test --frozen --all-features
}

package() {
    cd "$pkgname"
    install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/$pkgname"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
