# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=boss-bin
pkgver=3.0.23
pkgrel=1
pkgdesc="Dependency manager for Delphi and Lazarus"
arch=('x86_64' 'aarch64')
url="https://github.com/HashLoad/boss"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/boss_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/boss_Linux_arm64.tar.gz")
sha256sums_x86_64=('2231b567de5664bd47c70c4715bf2524cb045a9ddde668a6904d66aed8591839')
sha256sums_aarch64=('bacf63325845bbed174a1d8e105e73844806638eeef67568de44b253015e4407')

package() {
  install -Dm755 "boss" "${pkgdir}/usr/bin/boss"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
