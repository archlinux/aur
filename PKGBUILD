# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mc-monitor-bin
pkgver=1.22.0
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
sha256sums_x86_64=('6b2db7da7c36b55b969a76163da5335c038a975a79bf1b442af26b8dd7e97142')
sha256sums_aarch64=('f5fa7c8484b597ebef847f74775bfae8c0bca411c3c2826bdc8cbbd0cfb125dc')

package() {
  install -Dm755 "mc-monitor" "${pkgdir}/usr/bin/mc-monitor"
  install -Dm644 "LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
