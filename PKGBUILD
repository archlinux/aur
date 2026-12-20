# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=thunderdome-planning-poker-bin
pkgver=5.50.1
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
sha256sums_x86_64=('512aa3b0a01463ada938715d2ae12b7b7d27ff94a9f944d747b5c7be75266427')
sha256sums_aarch64=('5ef1f2ac646df5e06245e9a61654aa333c4f939df9070a7dc2ea2303feeaf1c9')

package() {
  install -Dm755 "thunderdome-planning-poker" "${pkgdir}/usr/bin/thunderdome-planning-poker"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
