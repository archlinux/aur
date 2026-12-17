# Maintainer: Kieran Moy <kfatyuip@gmail.com>

pkgname=termgram
pkgver=0.1.52
pkgrel=1
pkgdesc="A lightweight, keyboard-first Telegram client for the terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/iebb/termgram"
license=('MIT')
depends=(
    'glibc'
    'gcc-libs'
)
makedepends=('cargo')
optdepends=('xdg-utils: open files and links')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/iebb/termgram/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('5ab1d1c7d8acfbd7ac8038e76c21944abc4aeb2fb47b01a24dc44fe9c550aadb')

prepare() {
    cd "${pkgname}-${pkgver}"

    # Ignore the rust-toolchain.toml pin and use the system toolchain.
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target host-tuple
}

build() {
    cd "${pkgname}-${pkgver}"

    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    # The tarball has no .git, so the build script cannot derive the
    # commit-height version (0.1.<height>) on its own.
    export TERMGRAM_BUILD_VERSION="${pkgver}"
    cargo build --frozen --release --bin tg
}

package() {
    cd "${pkgname}-${pkgver}"

    install -Dm755 target/release/tg -t "${pkgdir}/usr/bin"
    install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
    install -Dm644 licenses/Yazi-MIT.txt -t "${pkgdir}/usr/share/licenses/${pkgname}"
    install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
}
