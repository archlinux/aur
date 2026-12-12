# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=revmux-bin
pkgver=0.5.0
pkgrel=1
pkgdesc="Supervised, auditable multi-agent code review"
arch=('x86_64' 'aarch64')
url="https://github.com/umputun/revmux"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/revmux_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/revmux_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('8386410776f0c3c6cf2b69b2ab891d3c50e16c339c4a47aeba96522900a7f339')
sha256sums_aarch64=('1edb892c4e83a621e09cbe43c984875a111a73bfd5154c8d620d07a1ad23cb9f')

package() {
  install -Dm755 "revmux" "${pkgdir}/usr/bin/revmux"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
