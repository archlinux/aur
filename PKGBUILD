# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mc-monitor-bin
pkgver=1.21.2
pkgrel=1
pkgdesc="Monitor Minecraft server status with Prometheus and InfluxDB output"
arch=('x86_64' 'aarch64')
url="https://github.com/itzg/mc-monitor"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/mc-monitor_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/mc-monitor_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('ac27a054bf51e2499c6b6114f8638cdd6fc1277ad750faa1ac175185bfe1a811')
sha256sums_aarch64=('b23d6e0985d82198eb0bf9e9cfd7d8b90faa4558c14c937fd1f37a2583021b7a')

package() {
  install -Dm755 "mc-monitor" "${pkgdir}/usr/bin/mc-monitor"
  install -Dm644 "LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
