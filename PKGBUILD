# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=autogitignore-bin
pkgver=0.1.3
pkgrel=1
pkgdesc="Search, preview and generate .gitignore files"
arch=('x86_64')
url="https://github.com/bilal-akag/autogitignore"
license=('MIT')
depends=('glibc' 'libgcc' 'openssl-3')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/autogitignore-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('e140a2ce7c3b23cb44aa186ad2325cd1ab58cfe1865840fa475eb61c4e181e75')

package() {
  install -Dm755 "autogitignore" "${pkgdir}/usr/bin/autogitignore"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
