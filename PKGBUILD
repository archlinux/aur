# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=arkeep-bin
pkgver=0.13.2
pkgrel=1
pkgdesc="Agent for Arkeep, self-hosted backup management for multiple servers"
arch=('x86_64' 'aarch64')
url="https://github.com/arkeep-io/arkeep"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/arkeep-agent_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/arkeep-agent_linux_arm64.tar.gz")
sha256sums_x86_64=('d004fe7902cdcb538c2e20c766e445e31c06f12c1fa27e08126925d2b95fa316')
sha256sums_aarch64=('ff01694145a53e81fcc825ab37bd23ecc211801b8568e3839e6ec8394ef145f1')

package() {
  install -Dm755 "arkeep-agent" "${pkgdir}/usr/bin/arkeep-agent"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
