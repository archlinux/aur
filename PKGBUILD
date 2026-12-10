# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mark-bin
pkgver=17.5.0
pkgrel=1
pkgdesc="Sync your markdown files with Confluence pages"
arch=('x86_64' 'aarch64')
url="https://github.com/kovetskiy/mark"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/mark_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/mark_Linux_arm64.tar.gz")
sha256sums_x86_64=('e7fab249dd2fdb2eb6273b9f009234bb215d93707b17a4ab85ae3cb26ca65c99')
sha256sums_aarch64=('be8e512609221f82fd0db44c729df2e5dbc9eeff40c26f01c25539efa24b9512')

package() {
  install -Dm755 "mark" "${pkgdir}/usr/bin/mark"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
