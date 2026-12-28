# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=portr-bin
pkgver=2.1.1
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
sha256sums_x86_64=('e8c8d8796bcfbe8260d412a9d2557d3d87126d428e35a4ff32a3deb58d76baf9')
sha256sums_aarch64=('2fbef257a37aea7940b8a1f059603e734163b5fc355887c538e8721ccf91b7ec')

package() {
  install -Dm755 "portr" "${pkgdir}/usr/bin/portr"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
