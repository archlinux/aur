# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=statlite-bin
pkgver=0.11.1
pkgrel=1
pkgdesc="Lightweight self-hosted application monitoring for small servers"
arch=('x86_64' 'aarch64')
url="https://github.com/PVRLabs/statlite"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/statlite_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/statlite_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('c2e27ee5588ebab73c18c72a9924bf165681740d3bcd1be545439546e5308deb')
sha256sums_aarch64=('52ae36509b616818eb200b54b51ebdd6bf26be7d9f427df7d8cb06aeb7853365')

package() {
  install -Dm755 "statlite" "${pkgdir}/usr/bin/statlite"
  install -Dm644 "LICENSE-Chart.js.md" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE-Orbitron.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
