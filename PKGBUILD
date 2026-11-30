# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=floe-bin
pkgver=1.12.8
pkgrel=1
pkgdesc="Encrypted peer-to-peer file transfer with no accounts or uploads"
arch=('x86_64' 'aarch64')
url="https://github.com/jannskiee/floe"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/floe_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/floe_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('cbc33036b8285f27432499c5be21aa21d32db160a891a16604f6114c4789e342')
sha256sums_aarch64=('961ac82b3d81ad777e596f7dca69f7e72b809c8619d0ac263814f3289a12d19d')

package() {
  install -Dm755 "floe" "${pkgdir}/usr/bin/floe"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
