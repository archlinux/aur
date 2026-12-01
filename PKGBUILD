# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=grafana-kiosk-bin
pkgver=1.0.14
pkgrel=1
pkgdesc="Kiosk utility for Grafana"
arch=('x86_64' 'aarch64')
url="https://github.com/grafana/grafana-kiosk"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/grafana/grafana-kiosk/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/grafana-kiosk.linux.amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/grafana-kiosk.linux.arm64")
sha256sums=('cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30')
sha256sums_x86_64=('7d2cae769c1a965ba676e16406816ffbd92a9ac88bc0432255019b1aa65b99a9')
sha256sums_aarch64=('5cced7017d22885e1e2f87eb158bc3fac85c019eef6bdd4f59c22cf6e9bf13a2')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/grafana-kiosk"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
