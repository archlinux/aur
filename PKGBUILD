# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=agentdock-bin
pkgver=1.2.0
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
sha256sums_x86_64=('fe48ff62941f9772eb753b84bcb0164c9250edf4c8c9993cd827eaaada5b7355')
sha256sums_aarch64=('842ab832930110b324d315c47628336b430b83d798abbb8699a89ce47e8992be')

package() {
  install -Dm755 "bin/agentdock" "${pkgdir}/usr/bin/agentdock"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
