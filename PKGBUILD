# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=thunderdome-planning-poker-bin
pkgver=5.53.0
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
sha256sums_x86_64=('d241271caef4d1c673a11a076946bd5550c84286069e9299ea9e453cd78e8fc0')
sha256sums_aarch64=('ea4c56f5a3afc4551e707dd8db61897e922a4cf9710ea8cc152f99e35ae6a291')

package() {
  install -Dm755 "thunderdome-planning-poker" "${pkgdir}/usr/bin/thunderdome-planning-poker"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
