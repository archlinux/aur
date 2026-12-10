# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=phi-bin
pkgver=0.30.5
pkgrel=1
pkgdesc="Fast coding agent with sub-agents and MCP support"
arch=('x86_64' 'aarch64')
url="https://github.com/pulseaiclub/phi"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/phi_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/phi_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('aae5e6704fd649824dee8b67bbffe5edc44c50ea32c554cba51ed713c155ab77')
sha256sums_aarch64=('7ab103a90810d0a14ba3570e3f919e29b2d3b29cfaea4d8553b5581da0998e96')

package() {
  install -Dm755 "phi" "${pkgdir}/usr/bin/phi"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
