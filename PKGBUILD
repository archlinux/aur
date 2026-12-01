# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=phi-bin
pkgver=0.30.3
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
sha256sums_x86_64=('85cd6e6de83d4cec30a3aeab6de1391fefcf394b3e00c98c590b00f4d1ed7065')
sha256sums_aarch64=('b5c27860f33dbcdd33ae3e6bdd0e0f8b5352bf3e407dc565aae3bed9a7811602')

package() {
  install -Dm755 "phi" "${pkgdir}/usr/bin/phi"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
