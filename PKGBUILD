# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=logchef-bin
pkgver=2.11.1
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
sha256sums_x86_64=('cb7db531fe604b1e1d767b566068c97003a589e60cbbd1686feb03d266675e64')
sha256sums_aarch64=('41c8e496a4174b0dc854a12cc7187a2b32c29ee9f3349b3d983b1b4a8f833769')

package() {
  install -Dm755 "logchef" "${pkgdir}/usr/bin/logchef"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
