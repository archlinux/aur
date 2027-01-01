# Maintainer: Xavier Olive <git@xoolive.org>
pkgname=decode1090-bin
pkgver=0.10.0
pkgrel=1
pkgdesc="Decode and demodulate Mode S and ADS-B in Rust/Python"
arch=('x86_64' 'aarch64')
url="https://github.com/xoolive/jet1090"
license=('MIT')
provides=('decode1090')
conflicts=('decode1090')

source_x86_64=("decode1090-${pkgver}-x86_64-unknown-linux-gnu.tar.xz::${url}/releases/download/v${pkgver}/decode1090-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("decode1090-${pkgver}-aarch64-unknown-linux-gnu.tar.xz::${url}/releases/download/v${pkgver}/decode1090-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('63ccb2d6a543854e823a0d52ae80a3869d1d7bd6f09e18e4e69ff72ff490e539')
sha256sums_aarch64=('293ad7d947fd736a3f4a8412979273cbe15e9007df148810a40372c550d90370')

package() {
    cd "decode1090-${CARCH}-unknown-linux-gnu"
    install -Dm755 "decode1090" "${pkgdir}/usr/bin/decode1090"
    install -Dm644 "readme.md" "${pkgdir}/usr/share/doc/decode1090/readme.md"
}
