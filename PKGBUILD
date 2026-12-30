# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=grom-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="btop-style terminal dashboards for Prometheus and Grafana"
arch=('x86_64' 'aarch64')
url="https://github.com/qf-studio/grom"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/grom_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/grom_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('8d4cd7b737a4b99da119d6cecd34c97cfb45ad0fe208003a2925840e35d9ca01')
sha256sums_aarch64=('86b9ee736f76b2b19b823d0825bddc32ec439c0714d50bf6fd96356c1a118cfc')

package() {
  install -Dm755 "grom" "${pkgdir}/usr/bin/grom"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
