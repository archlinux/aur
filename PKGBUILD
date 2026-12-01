# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=github_exporter-bin
pkgver=21.4.0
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
sha256sums_x86_64=('62c0e6f6437b9bf7d126ef730f78656a01d350062e241cea9135e6e89d337a42')
sha256sums_aarch64=('873b6253335de958f4c5cbcbf90d1c5c522b873e49ffcee61b1a4e6b3f4b3dd4')

package() {
  install -Dm755 "github_exporter" "${pkgdir}/usr/bin/github_exporter"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
