# Maintainer: Vyacheslav Konovalov <🦀vk@protonmail.com>

pkgname=protonmail-rs
pkgver=0.2.0
pkgrel=1
pkgdesc='Unofficial, pure-Rust Proton Mail client (CLI and MCP server)'
arch=('x86_64')
url='https://github.com/filippofinke/protonmail-rs'
license=('MIT')
depends=('glibc' 'libgcc' 'org.freedesktop.secrets')
makedepends=('cargo')
optdepends=(
    'xdg-utils: open browser for interactive CAPTCHA verification'
    'chromium: open CAPTCHA in an isolated browser window (--captcha-chrome)'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
b2sums=('75d4f151f6b0e21973cd50d6b3d459b427bfca1997440df2a7628018256a78f80f6cf4d73f8d842fa6887b8fb733134908b179c9aaf852aec63006f5231a8675')
options=('!lto')

prepare() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target host-tuple
}

build() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release --workspace
}

check() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen --workspace
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 target/release/protonmail-cli target/release/proton-mcp -t "$pkgdir/usr/bin"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
    install -Dm644 README.md docs/CLI.md -t "$pkgdir/usr/share/doc/$pkgname"
}
