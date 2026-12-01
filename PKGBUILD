# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mcpd-bin
pkgver=0.8.0
pkgrel=1
pkgdesc="Declaratively define and run MCP tools across environments"
arch=('x86_64' 'aarch64')
url="https://github.com/mozilla-ai/mcpd"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/mcpd_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/mcpd_Linux_arm64.tar.gz")
sha256sums_x86_64=('d4c30cf45e376a3fd209d7f47ea3ceff5226778667772baae1e5ae7b29fc9f5f')
sha256sums_aarch64=('5d77fa364c40bdc38a2b834ff899abf5757e05311e199bac3d342398a9bb3f29')

package() {
  install -Dm755 "mcpd" "${pkgdir}/usr/bin/mcpd"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
