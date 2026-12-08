# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=github_exporter-bin
pkgver=21.5.0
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
sha256sums_x86_64=('fa8a410d1d1684fe79bdde7c98095771ae6844e3afa5ea40bb245504bf39bb27')
sha256sums_aarch64=('ee5dae038b867437c5375264879ba6513ea0d75d41bc2e083d3c430cc1cf2167')

package() {
  install -Dm755 "github_exporter" "${pkgdir}/usr/bin/github_exporter"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
