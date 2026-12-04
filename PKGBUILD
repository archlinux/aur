# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=voiceblender-bin
pkgver=1.1.0
pkgrel=1
pkgdesc="Programmable voice AI platform with SIP and WebRTC call control"
arch=('x86_64' 'aarch64')
url="https://github.com/VoiceBlender/voiceblender"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/voiceblender_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/voiceblender_v${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('0bc2b51f49d21462265df4167b562637466f0997aa544fcfaf6ebf0b162295bc')
sha256sums_aarch64=('3f5c47993ddc2a3d7bcc208e28a12107b30aaca68a5f9a5a9e0cc0da30ea435f')

package() {
  install -Dm755 "voiceblender" "${pkgdir}/usr/bin/voiceblender"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
