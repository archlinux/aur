# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=yolorouter-bin
pkgver=0.3.1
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
sha256sums_x86_64=('7fcf969d6a6d3d2227fb3bbbad87cfb1c92111024e211ec5b85ab9add9031e7c')
sha256sums_aarch64=('33dc8d1f552b5f6a7e715ba9a56c75f2b88445bef1f3f8ec6294d47e4e07a0a5')

package() {
  install -Dm755 "yolorouter" "${pkgdir}/usr/bin/yolorouter"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
