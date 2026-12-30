# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=portr-bin
pkgver=2.2.2
pkgrel=1
pkgdesc="Expose local http, tcp or websocket connections to the public internet"
arch=('x86_64' 'aarch64')
url="https://github.com/amalshaji/portr"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/portr_${pkgver}_Linux_x86_64.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::${_dl}/portr_${pkgver}_Linux_arm64.zip")
sha256sums_x86_64=('08d578f260c0bde8964170361fccdaca721f2a74d98017fd0f41119757c45650')
sha256sums_aarch64=('e2f645cfae2176473d4dd24d4f9fd8a184f8114b4d3c1a577eb278b176d40b11')

package() {
  install -Dm755 "portr" "${pkgdir}/usr/bin/portr"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
