# Maintainer: willow <willow@purring.fyi>

pkgname=foreman
pkgver=1.7.3
pkgrel=3
pkgdesc='Toolchain manager for Roblox projects'
arch=('aarch64' 'i686' 'x86_64')
url='https://github.com/Roblox/foreman'
license=('MIT')
depends=('bzip2' 'glibc' 'libgcc' 'openssl-3')
makedepends=('cargo')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
b2sums=('d092bfeac883e8b5e7d381cfadc2896f2dde63e31d1508678968cf8027a0b4c6f7c6c03917a0898aa039a902d9972e07dfa799ae4745256028baf34a6e46c89f')

prepare() {
    export RUSTUP_TOOLCHAIN=stable

    cd "${pkgname}-${pkgver}"
    cargo fetch --locked --target host-tuple
}

build() {
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    export OPENSSL_NO_VENDOR=1
    export OPENSSL_LIB_DIR=/usr/lib/openssl-3
    export OPENSSL_INCLUDE_DIR=/usr/include/openssl-3

    cd "${pkgname}-${pkgver}"
    cargo build --frozen --release
}

check() {
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    export OPENSSL_NO_VENDOR=1
    export OPENSSL_LIB_DIR=/usr/lib/openssl-3
    export OPENSSL_INCLUDE_DIR=/usr/include/openssl-3

    cd "${pkgname}-${pkgver}"
    cargo test --frozen -- \
        --skip snapshot_install_all_tools_before_failing
}

package() {
    cd "${pkgname}-${pkgver}"
    install -Dm755 -t "${pkgdir}/usr/bin" "target/release/${pkgname}"
    install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" LICENSE.txt
}
