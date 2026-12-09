# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kminion-bin
pkgver=2.6.3
pkgrel=1
pkgdesc="Prometheus exporter for Apache Kafka"
arch=('x86_64' 'aarch64')
url="https://github.com/redpanda-data/kminion"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/kminion_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/kminion_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('b497a61273ac2783d0e317e59d0765ab233463743db27fdc3e4f1c954262a957')
sha256sums_aarch64=('d0a835fa8516ae6e6491ad5df8f4311c4d13853bae4771c47e50586b8bb69797')

package() {
  install -Dm755 "kminion" "${pkgdir}/usr/bin/kminion"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
