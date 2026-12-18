# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=logchef-bin
pkgver=2.9.0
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
sha256sums_x86_64=('fba638d74d0dd51a81aee82c6cf061a78a8d2c8de6ca047acd1579784586dc42')
sha256sums_aarch64=('b00c322364964c15b998cba9b2a42bf12737d4a79ef8ca470f23bfeadc518dba')

package() {
  install -Dm755 "logchef" "${pkgdir}/usr/bin/logchef"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
