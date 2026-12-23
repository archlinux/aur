# Maintainer: denisotree <denisotree@users.noreply.github.com>
# AUR package: rowq  (builds from source)
# AUR page: https://aur.archlinux.org/packages/rowq

pkgname=rowq
pkgver=1.1.0
pkgrel=1
pkgdesc="Query rows in tables, documents and databases from the terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/denisotree/rowq"
license=('Apache-2.0')
depends=()
makedepends=('rust' 'cargo')
# makepkg's LTO makes GCC write DuckDB and SQLite as GCC bytecode, which Rust's linker
# (lld) cannot read: every symbol of theirs ends up undefined.
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('5597dd9e42697584a84630a3399f83fc01f37596be18f1d1aa5699ed713006e6')

prepare() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --release --frozen
}

# No check(): it would compile the whole tree again for the tests CI already runs on
# Linux, doubling every install.

package() {
    cd "$pkgname-$pkgver"

    # Main binary
    install -Dm755 "target/release/rowq" "$pkgdir/usr/bin/rowq"

    # License
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    # Documentation
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
