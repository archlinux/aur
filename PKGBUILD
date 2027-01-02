# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=harness9-server-bin
pkgver=2.5.0
pkgrel=1
pkgdesc="Local-first AI agent runtime as an HTTP/SSE server"
arch=('x86_64' 'aarch64')
url="https://github.com/ZhangShenao/harness9"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/ZhangShenao/harness9/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/harness9-server_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/harness9-server_${pkgver}_linux_arm64.tar.gz")
sha256sums=('5a1201bcde46cca602d94cfa8b8c8823269f2b97547d3d323b984b43a65b1940')
sha256sums_x86_64=('d33965906de3d5fb9f4b47051f5b209290d3870a6ec37a0ac546d0197899862d')
sha256sums_aarch64=('6954cd56ecfafa46a022f2cc4a675b6c42d931e6dfcd95242a112944cf85ad06')

package() {
  install -Dm755 "harness9-server" "${pkgdir}/usr/bin/harness9-server"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
