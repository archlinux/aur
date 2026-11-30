# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=jargo-bin
pkgver=1.1.0
pkgrel=1
pkgdesc="Real-time voice AI agents over WebRTC, phone and LiveKit"
arch=('x86_64')
url="https://github.com/gojargo/jargo"
license=('BSD-2-Clause')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/jargo_${pkgver}_linux_amd64.tar.gz")
sha256sums_x86_64=('b774392c41821b2ad5ec941a7e8139122ac714ebc8ff1a6c9d47e385ce66517b')

package() {
  install -Dm755 "jargo-echo" "${pkgdir}/usr/bin/jargo-echo"
  install -Dm755 "jargo-voicebot" "${pkgdir}/usr/bin/jargo-voicebot"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
