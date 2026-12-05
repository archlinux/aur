# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=autograf-bin
pkgver=3.0.0
pkgrel=1
pkgdesc="Generate Grafana dashboards from the metrics in Prometheus"
arch=('x86_64')
url="https://github.com/fusakla/autograf"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/autograf_${pkgver}_linux_amd64.tar.gz")
sha256sums_x86_64=('229004e7e6f6622c16cc3d6d5861cc2d2cd272a28fee7312dd9597b011ba2760')

package() {
  install -Dm755 "autograf" "${pkgdir}/usr/bin/autograf"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
