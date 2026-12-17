# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=harness9-server-bin
pkgver=2.1.4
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
sha256sums_x86_64=('dfecd15b2b7dfcb0122f341a81398692f2704c1b1812345f5a5b5762f62981ab')
sha256sums_aarch64=('48bde9757ef384ea31147154fa09037059917472a88e134a0f8c0934670b65ed')

package() {
  install -Dm755 "harness9-server" "${pkgdir}/usr/bin/harness9-server"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
