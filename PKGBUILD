# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=boss-bin
pkgver=3.0.20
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
sha256sums_x86_64=('dff06708fdebb3784172b6416d1ebaaa34653b576d5f4c4e633a86c498fdd057')
sha256sums_aarch64=('23f34f15aba749b1ec8e5d74a0617c89caec2a83668049ab8a86e222b3572918')

package() {
  install -Dm755 "boss" "${pkgdir}/usr/bin/boss"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
