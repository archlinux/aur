# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=keybr-tui-bin
pkgver=0.4.1
pkgrel=1
pkgdesc="Adaptive touch-typing practice that finds the keys slowing you down and drills them"
arch=('x86_64')
url="https://github.com/y0sif/keybr-tui"
license=('AGPL-3.0-only')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/keybr-tui-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('264494af789789625fb7f71ecc169d0bbd42bcfa0b554dc52f85ccb87b438ece')

package() {
  install -Dm755 "keybr-tui" "${pkgdir}/usr/bin/keybr-tui"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
