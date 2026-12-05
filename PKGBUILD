# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=bigtext-bin
pkgver=0.19.1
pkgrel=1
pkgdesc="Editor and log viewer for very large files"
arch=('x86_64')
url="https://github.com/erkinbek/bigtext"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/erkinbek/bigtext/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/bigtext-linux-x64.tar.gz")
sha256sums=('1abe148c0be194a1fcdb711bc2668141a2db0fa6a03974698ff27905448966bf')
sha256sums_x86_64=('ba425aa3cd9701c09f7eed4e9074a0fef6a4f231c0ac3441f45ebfd2e2264fbe')

package() {
  install -Dm755 "bigtext-linux-x64/bigtext" "${pkgdir}/usr/bin/bigtext"
  install -Dm755 "bigtext-linux-x64/bigtext-cli" "${pkgdir}/usr/bin/bigtext-cli"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "bigtext-linux-x64/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}

