# Maintainer: Liquiqe <Liquiqe@ya.ru>

pkgname=nami
pkgver=0.2.0
pkgrel=1
pkgdesc="Multi-connection download accelerator and two-stage TUI wrapper for paru on Arch Linux"
arch=('x86_64' 'aarch64')
url="https://github.com/lqsaf/nami"
license=('MIT')
depends=('paru' 'pacman' 'sudo' 'openssl' 'gcc-libs')
makedepends=('cargo' 'pkgconf')
optdepends=(
    'wl-clipboard: clipboard copy support on Wayland'
    'xclip: clipboard copy support on X11'
    'xsel: clipboard copy support on X11'
    'ttf-fira-code: Fira Code progress bar and spinner glyphs'
)
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('b4893063c91c82a0c580c480708bf999ec0b96e9744e7f9a3391135d63f5bab4')

prepare() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release --all-features
}

check() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo test --frozen --all-features
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/$pkgname"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
