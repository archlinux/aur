# Maintainer: Glucy2 <glucy-2@outlook.com>

pkgname=ifrextractor-rs
pkgver="1.7.0"
pkgrel="1"
pkgdesc="Rust utility to extract UEFI IFR data found in a binary file into human-readable text."
arch=(
    "x86_64"
    "i686"
    "aarch64"
    "armv7h"
    "armv6h"
    "armv5tel"
    "mips"
    "mipsel"
    "mips64"
    "mips64el"
    "riscv64"
)
makedepends=('cargo')
url="https://github.com/LongSoft/IFRExtractor-RS"
license=('BSD-2-Clause')

source=("https://github.com/LongSoft/IFRExtractor-RS/archive/refs/tags/v${pkgver}.tar.gz")

sha256sums=('4f68f15f52196a01d93bef37788b8b978b506c324af01935c33766c4319e54be')

prepare() {
    export RUSTUP_TOOLCHAIN=stable
    cd "${srcdir}/IFRExtractor-RS-${pkgver}"
    cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
    export RUSTUP_TOOLCHAIN=stable
    cd "${srcdir}/IFRExtractor-RS-${pkgver}"
    cargo build --frozen --release --all-features
}

package() {
    install -Dm0755 "${srcdir}/IFRExtractor-RS-${pkgver}/target/release/ifrextractor" "${pkgdir}/usr/bin/ifrextractor"
    install -Dm0644 "${srcdir}/IFRExtractor-RS-${pkgver}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    install -Dm0644 "${srcdir}/IFRExtractor-RS-${pkgver}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
