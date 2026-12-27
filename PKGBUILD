# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=agentsmith-bin
pkgver=0.11.0
pkgrel=1
pkgdesc="Model-agnostic operating harness for AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/PromptPartner/agentsmith"
license=('MIT')
depends=('glibc' 'zlib')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/PromptPartner/agentsmith/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/agentsmith-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/agentsmith-linux-arm64.tar.gz")
sha256sums=('36f2a62d8e883159fb6743cd04db4a40728d91640c2398a2782eec5d8f7dd3b7')
sha256sums_x86_64=('0bdcdc8dc0e14e4471376dbeddb53ce1c1f5398c2f3dc47e0f1b129b05c1ea22')
sha256sums_aarch64=('a27b2860ca6905f0515e4c72804dbcb2fab6b3842be63e9fd715f32a72b47451')

package() {
  install -Dm755 "agentsmith" "${pkgdir}/usr/bin/agentsmith"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
