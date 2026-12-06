# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=stoic-bin
pkgver=0.7
pkgrel=1
pkgdesc="Command line app for daily journaling with plain-text files"
arch=('x86_64' 'aarch64')
url="https://github.com/skatkov/stoic"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/stoic_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/stoic_Linux_arm64.tar.gz")
sha256sums_x86_64=('67f81b4dc349b9953e2e2c5f3457babc089a19a1034177980d37a0540ab4f3c7')
sha256sums_aarch64=('f8ac3ba64dbe029e4200a294236550359aa16f0120fd50b84f6ac13bbdb2a09e')

package() {
  install -Dm755 "stoic" "${pkgdir}/usr/bin/stoic"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
