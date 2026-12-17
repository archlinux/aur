# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=voiceblender-bin
pkgver=1.1.1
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
sha256sums_x86_64=('3bba6d51ee5c56a1ab23c3f6a1e978f1af2cae9705b800f708e493ba366cc5e0')
sha256sums_aarch64=('e432edb6514eb8cbec856d50dacb1f468cee738dcab8ed8bc3fc6fd5c9d8991a')

package() {
  install -Dm755 "voiceblender" "${pkgdir}/usr/bin/voiceblender"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
