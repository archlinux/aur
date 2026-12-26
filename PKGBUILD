# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=whycodes-bin
pkgver=0.6.45
pkgrel=1
pkgdesc="A fast, provider-independent AI coding agent for the terminal that works with hosted APIs"
arch=('x86_64')
url="https://github.com/whycorporation/whycodes"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/whycodes-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('83947e36977248657d6bc81c69ca2360f4c753f0ac1941fa30fa23242adad754')

package() {
  install -Dm755 "whycodes" "${pkgdir}/usr/bin/whycodes"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
