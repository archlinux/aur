# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=yolorouter-bin
pkgver=0.3.0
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
sha256sums_x86_64=('6536bc7d43c9f179cd4ae5d53d1347555eb268e0a9f96fa95a85bc7c175b1350')
sha256sums_aarch64=('8852b63eb8dbd04351befe03f7dfdcb3f81973fb38a313a4d6c6091f6a2b31e0')

package() {
  install -Dm755 "yolorouter" "${pkgdir}/usr/bin/yolorouter"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
