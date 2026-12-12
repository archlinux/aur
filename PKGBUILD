# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=red-editor-bin
pkgver=0.14.0
pkgrel=1
pkgdesc="Vim-like modal text editor"
arch=('x86_64')
url="https://github.com/codersauce/red"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}" 'red')
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/red-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('7ec5e1d0811931fc30779579cc2a53497f724de7a0e426f09973ec1d0c209e7e')

package() {
  install -Dm755 "./red" "${pkgdir}/usr/bin/red-editor"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
