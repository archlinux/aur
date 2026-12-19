# Maintainer: Vyacheslav Konovalov <🦀vk@protonmail.com>

pkgname=protonmail-rs-git
_pkgname=${pkgname%-git}
pkgver=0.1.1.r15.g3146049
pkgrel=1
pkgdesc='Unofficial, pure-Rust Proton Mail client (CLI and MCP server)'
arch=('x86_64')
url='https://github.com/luiscuellar31/protonmail-rs'
license=('MIT')
depends=('glibc' 'libgcc' 'org.freedesktop.secrets')
makedepends=('cargo' 'git')
optdepends=(
    'xdg-utils: open browser for interactive CAPTCHA verification'
    'chromium: open CAPTCHA in an isolated browser window (--captcha-chrome)'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("git+$url.git#branch=dev/luiscuellar31")
b2sums=('SKIP')
options=('!lto')

pkgver() {
    cd "$_pkgname"
    local ver
    ver=$(sed -n '/^\[workspace\.package\]/,/^\[/ s/^version = "\(.*\)"/\1/p' Cargo.toml)
    printf '%s.r%s.g%s' "$ver" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
    cd "$_pkgname"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target host-tuple
}

build() {
    cd "$_pkgname"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release --workspace
}

check() {
    cd "$_pkgname"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen --workspace
}

package() {
    cd "$_pkgname"
    install -Dm755 target/release/protonmail-cli target/release/proton-mcp -t "$pkgdir/usr/bin"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
    install -Dm644 README.md docs/CLI.md -t "$pkgdir/usr/share/doc/$pkgname"
}
