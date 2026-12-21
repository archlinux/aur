# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=agentdock-bin
pkgver=1.3.0
pkgrel=1
pkgdesc="Secure MCP runtime for AI agents to operate local machines, servers and containers"
arch=('x86_64' 'aarch64')
url="https://github.com/uvwt/agentdock"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/uvwt/agentdock/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/agentdock_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/agentdock_linux_arm64.tar.gz")
sha256sums=('52329d75f907341ab1b9ef45c762b3b113cf2cf54182aad3abb052816fe16ef1')
sha256sums_x86_64=('e4bdfb5d068a806deb75c3478e26f28a5f77b294f77441842a89a0ec50eb7279')
sha256sums_aarch64=('5c6ee73c4744438a30b249de7b38839a455faee788069f963cf5a0acde8f89e9')

package() {
  install -Dm755 "bin/agentdock" "${pkgdir}/usr/bin/agentdock"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
