# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=thunderdome-planning-poker-bin
pkgver=5.21.0
pkgrel=1
pkgdesc="Agile planning poker, sprint retro and story mapping tool"
arch=('x86_64' 'aarch64')
url="https://github.com/StevenWeathers/thunderdome-planning-poker"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/thunderdome-planning-poker_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/thunderdome-planning-poker_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('a74e6c844ef079fa543cfdd17987da3bab906809d8bf132aaff76be3e85f2f02')
sha256sums_aarch64=('4c780edb434ac3bed362790587fc689ae1382fd6b77f8c63bb95c57cac3daeb6')

package() {
  install -Dm755 "thunderdome-planning-poker" "${pkgdir}/usr/bin/thunderdome-planning-poker"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
