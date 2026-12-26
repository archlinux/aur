# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=niks3-bin
pkgver=1.20.0
pkgrel=1
pkgdesc="S3-backed Nix binary cache with garbage collection"
arch=('x86_64' 'aarch64')
url="https://github.com/Mic92/niks3"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/niks3_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/niks3_Linux_arm64.tar.gz")
sha256sums_x86_64=('cf81af96f51272f6e9641da7e0b96784135c2a38014dbb47701c0663ae026f4d')
sha256sums_aarch64=('1b36a974f72979c9032e68a300b5399ed163da4bd5127b85fdb5be139a48d043')

package() {
  install -Dm755 "niks3" "${pkgdir}/usr/bin/niks3"
  install -Dm755 "niks3-server" "${pkgdir}/usr/bin/niks3-server"
  install -Dm755 "niks3-hook" "${pkgdir}/usr/bin/niks3-hook"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
