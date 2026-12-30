# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=github_exporter-bin
pkgver=22.0.0
pkgrel=1
pkgdesc="Prometheus exporter for GitHub"
arch=('x86_64' 'aarch64')
url="https://github.com/promhippie/github_exporter"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/github-exporter-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/github-exporter-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('7464dba1d08f014f634b02348b6e4c704c8cf02280f026ff2f8972b5ff2c1248')
sha256sums_aarch64=('97ecbe9b68f780908a62b9fe8f18dd9887b6b9b8b39b1b8b53ff786ce3d26833')

package() {
  install -Dm755 "github_exporter" "${pkgdir}/usr/bin/github_exporter"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
