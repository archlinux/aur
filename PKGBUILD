# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=airpipe-bin
pkgver=5.2.0
pkgrel=1
pkgdesc="Send files between your terminal and any device by scanning a QR code"
arch=('x86_64' 'aarch64')
url="https://github.com/Sanyam-G/Airpipe"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/Sanyam-G/Airpipe/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/airpipe-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/airpipe-linux-arm64")
sha256sums=('c9481fc580be43cca977ce590f61c645f1f73f0ef25b5d1cd94c022481606acb')
sha256sums_x86_64=('3a903051ef72d0c46b1d53066aaa49288b2511fe13a0e2724f9a19a3ebe9d84f')
sha256sums_aarch64=('a7e8611c6436960d0364b24d0203542625d434656d3e0cb146a0591df781dde1')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/airpipe"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
