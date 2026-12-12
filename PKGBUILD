# Maintainer: vani-tty1 <giovannirafanan609@gmail.com>
pkgname=vlp
pkgver=2.0.0
pkgrel=1
pkgdesc="A cli tool that parses pacman.log"
arch=('x86_64' 'aarch64')
url="https://github.com/vani-tty1/vlp"
license=('GPL-3.0-or-later')
options=(!debug)
depends=('gcc-libs' 'glibc')
makedepends=('cargo')
optdepends=('pacman-contrib: pacdiff support for --show-warnings')
source=("$pkgname-$pkgver.tar.gz::https://github.com/vani-tty1/vlp/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('acaa9ca594c3c51946a5d88b521e5227caf414e47bc29c8f92ef1cab0ed7251c')

prepare() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

check() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen
}

package() {
    cd "$pkgname-$pkgver"

    install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
    install -Dm644 "completions/$pkgname" "$pkgdir/usr/share/bash-completion/completions/$pkgname"

    sed -e 's/@DATE@/July 2026/' \
        -e "s/@PROJECT_NAME@/$pkgname/" \
        -e "s/@VERSION@/$pkgver/" \
        "man/$pkgname.1.in" > "$pkgname.1"
    install -Dm644 "$pkgname.1" "$pkgdir/usr/share/man/man1/$pkgname.1"
}
