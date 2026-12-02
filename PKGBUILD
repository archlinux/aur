# Maintainer: Bhanupong Petchlert <bpetlert@gmail.com>
pkgname=pacman-mirrorup
pkgver=1.2.0
pkgrel=1
pkgdesc="A program to retrieve the best and latest Pacman mirror list based on user's geography"
arch=('x86_64')
url="https://github.com/bpetlert/pacman-mirrorup"
license=('GPL-3.0-or-later')
depends=()
makedepends=(cargo)
options=(!lto)

source=("${pkgname}-${pkgver}.tar.gz::https://github.com/bpetlert/${pkgname}/archive/${pkgver}.tar.gz")
b2sums=('96c89f4677927d3f3468463dee0a59689eddddddebaade0f481bfccb2a27c5730dbc2f9e2dfd49ef1ebfed2c138c08790d43175a7a7fb5cd446bb4cd136f1cfd')

prepare() {
    cd "${pkgname}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target host-tuple
}

build() {
    cd "${pkgname}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

package() {
    cd "${pkgname}-${pkgver}"
    install -vDm755 -t "${pkgdir}/usr/bin" target/release/pacman-mirrorup
    install -vDm644 -t "${pkgdir}/usr/lib/systemd/system" pacman-mirrorup.service
    install -vDm644 -t "${pkgdir}/usr/lib/systemd/system" pacman-mirrorup.timer
    install -vDm644 -t "${pkgdir}/usr/share/doc/${pkgname}" README.md
}
