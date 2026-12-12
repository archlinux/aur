# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=yolorouter-bin
pkgver=0.3.2
pkgrel=1
pkgdesc="Self-hosted OpenAI-compatible LLM gateway with multi-provider failover"
arch=('x86_64' 'aarch64')
url="https://github.com/yolorouter/yolorouter"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/yolorouter_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/yolorouter_v${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('2eb5570c4c46823f6a4a0fb47effed0502a7ef10b7d02d8b6e00df30dc644533')
sha256sums_aarch64=('3f0af11ab34d93864ebc8c9a00049ce2d100d2c43fd7854db08dd9c687380a6f')

package() {
  install -Dm755 "yolorouter" "${pkgdir}/usr/bin/yolorouter"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
