# Maintainer: ponleou <dev dot ponleousk at gmail dot com>

pkgname=pyroclast
pkgver=0.5.11
pkgrel=1
pkgdesc="From-scratch Rust/HIP inference engine for NemoChonk Nano 95B on RDNA 3 and RDNA 4 Radeons (tested on RX 7900 XTX): page-locked experts, CPU/GPU split, draft guessing, OpenAI-compatible server. With measured benchmarks. (Engine only)"
arch=('x86_64')
url="https://github.com/AlienTekOrigin/Pyroclast"
license=('custom:Pyroclast-noncommercial-license')
depends=('rocm-hip-sdk')
makedepends=('rust' 'rocm-hip-sdk')
conflicts=('pyroclast-bin' 'pyroclast-git')
source=("$pkgname-$pkgver.tar.gz::https://github.com/AlienTekOrigin/Pyroclast/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('bee0b6e00d66386f03f995ace90796d0c74ccdefd462bcd1b2dad2b79fab9167')

build() {
    cd "${pkgname^}-${pkgver}"
    cargo build --release
}

package() {
    cd "${pkgname^}-${pkgver}"
    install -Dm755 "target/release/pyroclast" "${pkgdir}/usr/bin/${pkgname}"
    install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
