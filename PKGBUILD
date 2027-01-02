# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pipelock-bin
pkgver=3.10.0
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
sha256sums_x86_64=('a1c650ede58cc876b8ea1a0178c615de586498b515f5b5d6bf8937cc9ff2d85c')
sha256sums_aarch64=('58d2667baf21e31f22073c4ec1d145589e14faea7249196faea63ec92346f868')

package() {
  install -Dm755 "pipelock" "${pkgdir}/usr/bin/pipelock"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
