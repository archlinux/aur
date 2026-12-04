# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mysqlrouter_exporter-bin
pkgver=6.0.1
pkgrel=1
pkgdesc="Prometheus exporter for MySQL Router"
arch=('x86_64' 'aarch64')
url="https://github.com/rluisr/mysqlrouter_exporter"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/mysqlrouter_exporter_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/mysqlrouter_exporter_linux_arm64.tar.gz")
sha256sums_x86_64=('ed7ad822b366d81e7717bb765a905b5dc03bb77299ba8425d8a5f4c83907e8f0')
sha256sums_aarch64=('7dc3c0f6461895bec81998437d63a651cd1343a1eca875755e1c091d52d1c71e')

package() {
  install -Dm755 "mysqlrouter_exporter" "${pkgdir}/usr/bin/mysqlrouter_exporter"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
