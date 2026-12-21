# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pipelock-bin
pkgver=3.9.0
pkgrel=1
pkgdesc="Firewall for AI agents covering MCP security and network egress"
arch=('x86_64' 'aarch64')
url="https://github.com/pipelab-org/pipelock"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/pipelock_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/pipelock_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('44b9651a8a26f3b1a488959d9168644cdc0b0d18b5efd509e4db4f6ca983b31c')
sha256sums_aarch64=('4177ed8bcec9199383c933abc09aef23ef4944e213ad3105dc65f04e62e0e5c1')

package() {
  install -Dm755 "pipelock" "${pkgdir}/usr/bin/pipelock"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
