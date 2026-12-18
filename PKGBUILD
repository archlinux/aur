# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mcpd-bin
pkgver=0.10.1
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
sha256sums_x86_64=('84f7b90654b2a4c2ba5c8847229ec455952b06f1fcdbcbc9a5a9ae396901993e')
sha256sums_aarch64=('c9a21a0fe7cb2dfba4f99994f1b02a0f3e5fe1c12f8ad6eb4d01441d18c58037')

package() {
  install -Dm755 "mcpd" "${pkgdir}/usr/bin/mcpd"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
