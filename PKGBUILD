# Maintainer: Celeo <mattboulanger@fastmail.com>

pkgname=roc-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='A fast, friendly, functional programming language'
arch=('x86_64' 'aarch64')
url='https://www.roc-lang.org'
license=('UPL-1.0')
provides=('roc')
conflicts=('roc')
options=('!strip' '!debug')

source_x86_64=("https://github.com/roc-lang/roc/releases/download/${pkgver}/roc-linux_x86_64-${pkgver}.tar.gz")
source_aarch64=("https://github.com/roc-lang/roc/releases/download/${pkgver}/roc-linux_arm64-${pkgver}.tar.gz")
sha256sums_x86_64=('40f3e43f762dbf18597201739a6f645badcd05edbf9ea353805c5453a9336cfd')
sha256sums_aarch64=('635c38a0128fdc77cfe4f225ecd2e213e24f04fe65e3ccbafea5ca20e041d01f')

package() {
    local _arch="${CARCH/aarch64/arm64}"

    cd "${srcdir}/roc-linux_${_arch}-${pkgver}"

    install -Dm755 roc "${pkgdir}/usr/bin/roc"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 legal_details "${pkgdir}/usr/share/licenses/${pkgname}/legal_details"
}
