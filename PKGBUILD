# Maintainer: Simone Cimarelli <aquilairreale@ymail.com>

pkgname=adb-pairqr
pkgver=1.0.0
pkgrel=1
pkgdesc="Pair Android devices for Wireless Debugging by QR code, as Android Studio does"
arch=('x86_64' 'pentium4' 'aarch64')
url="https://github.com/AquilaIrreale/${pkgname}"
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc')
makedepends=('cargo')
optdepends=('android-tools: local ADB server')
source=("${pkgname}-${pkgver}.tar.gz::https://static.crates.io/crates/${pkgname}/${pkgname}-${pkgver}.crate")
sha512sums=('e5a496d4fad19befab7cd5b8b05654273d2a2877401791df5d30d652159fc887d7dff678d980c99185e5463c6b878c93d9d24d00b901d694e7e94c173b31d0c3')

prepare() {
    cd "${pkgname}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "${pkgname}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

check() {
    cd "${pkgname}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    cargo test --frozen
}

package() {
    cd "${pkgname}-${pkgver}"
    install -Dm755 "target/release/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
