# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kminion-bin
pkgver=2.7.0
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
sha256sums_x86_64=('974c7b008099f1017b60a16476abe3e3788961810e529a1edccfa75b2b35710f')
sha256sums_aarch64=('7c07c85e848302c1df29a21c02fbea2c72043d6a79b3c01b7f345b9f941b841c')

package() {
  install -Dm755 "kminion" "${pkgdir}/usr/bin/kminion"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
