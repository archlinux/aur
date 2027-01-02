# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rings-bin
pkgver=1.1.0
pkgrel=1
pkgdesc="Browser-native peer-to-peer network over WebRTC with a Chord DHT"
arch=('x86_64' 'aarch64')
url="https://github.com/RingsNetwork/rings"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/RingsNetwork/rings/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/rings-v${pkgver}-x86_64-unknown-linux-musl.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::${_dl}/rings-v${pkgver}-aarch64-unknown-linux-gnu.zip")
sha256sums=('0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0')
sha256sums_x86_64=('df6eabe453b104b9e983d2cbef6d613f4b12c7c5c54445a6d2050a81c1459edc')
sha256sums_aarch64=('d11e0d94bd749696f28cf473deb51387c825a26c6480da45ae864c3ea5fc0b05')

package() {
  install -Dm755 "rings" "${pkgdir}/usr/bin/rings"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
