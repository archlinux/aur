# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=futon-bin
pkgver=1.4.2
pkgrel=1
pkgdesc="TUI manga reader"
arch=('x86_64' 'aarch64')
url="https://github.com/KabosuNeko/Futon"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/futon_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/futon_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('0249ffafaa6902ae163f6870804206ddcb5bd3694c5da58a29a62a02650e7cc5')
sha256sums_aarch64=('50aad818a7b416ea2ce15719388c3ad230042b932e7d696b3c7201b90e537fad')

package() {
  install -Dm755 "futon" "${pkgdir}/usr/bin/futon"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
