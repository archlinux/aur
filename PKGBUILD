# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=logchef-bin
pkgver=2.11.0
pkgrel=1
pkgdesc="Self-hosted log analytics for ClickHouse, VictoriaLogs and Grafana Loki"
arch=('x86_64' 'aarch64')
url="https://github.com/mr-karan/logchef"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/logchef_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/logchef_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('6e323ee35320fc4b771bc156dd7f28964dbef2e35b860e03dd5a5afc3c7574bf')
sha256sums_aarch64=('5add041713ae8a571fd85f3dabb717211ec59885fe7a87e77c8e2454b265295e')

package() {
  install -Dm755 "logchef" "${pkgdir}/usr/bin/logchef"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
