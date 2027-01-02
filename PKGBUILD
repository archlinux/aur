# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dtlspipe-bin
pkgver=1.9.2
pkgrel=1
pkgdesc="Generic DTLS wrapper for UDP sessions"
arch=('x86_64' 'aarch64')
url="https://github.com/SenseUnit/dtlspipe"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/SenseUnit/dtlspipe/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/dtlspipe.linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/dtlspipe.linux-arm64")
sha256sums=('d0e15af2688f9ee3db8b4cf033b04fc1dcae804b671cbb8bd86a756dab2d6cb6')
sha256sums_x86_64=('6f9634eea3a200a51f6910f9fdcc5fc380a29b02268dfbd9e5490a54ecf1f95d')
sha256sums_aarch64=('8d811e532c93b591d6f15dc11e297d4ee1c80a0e5972719ff91496fd00d480ba')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/dtlspipe"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
