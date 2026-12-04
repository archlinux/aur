# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=whycodes-bin
pkgver=0.6.41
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
sha256sums_x86_64=('a1514aa745466ae0246d16729a4e4ea2aebfc2a4c8c6700bedd57a71aece723e')

package() {
  install -Dm755 "whycodes" "${pkgdir}/usr/bin/whycodes"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
