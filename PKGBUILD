# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=thunderdome-planning-poker-bin
pkgver=5.60.0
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
sha256sums_x86_64=('35b81f6bb10dade25e8b467789aac82f6c3c9b0821a91193860fe2c4cbee4231')
sha256sums_aarch64=('fbf8a4e26ba24515a28630aeb4abb0719b78ba5b0a66370e7245e313e35efc31')

package() {
  install -Dm755 "thunderdome-planning-poker" "${pkgdir}/usr/bin/thunderdome-planning-poker"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
