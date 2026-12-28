# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cameradar-bin
pkgver=6.2.2
pkgrel=1
pkgdesc="Cameradar hacks its way into RTSP videosurveillance cameras"
arch=('x86_64' 'aarch64')
url="https://github.com/Ullaakut/cameradar"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/cameradar_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cameradar_linux_arm64.tar.gz")
sha256sums_x86_64=('6dd0fc9d1782bd63d94891e0b8cd3946cd024da5d1dfa197afda4dcfaec96017')
sha256sums_aarch64=('3500b1618dd35b51813679ae4e308a9f035a6870554be8a79470412b52de063b')

package() {
  install -Dm755 "cameradar" "${pkgdir}/usr/bin/cameradar"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
