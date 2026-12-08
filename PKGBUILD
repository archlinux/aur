# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=drift-review-bin
pkgver=0.32.0
pkgrel=1
pkgdesc="Review uncommitted changes like a pull request in the terminal, with GitHub and GitLab PR review"
arch=('x86_64' 'aarch64')
url="https://github.com/tothalex/drift"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}" 'drift-bin' 'drift-git' 'drift-tui-bin')
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/tothalex/drift/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/drift-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/drift-linux-aarch64.tar.gz")
sha256sums=('28dc68e7fb1e0a666a92b69d6889c660268806fafe46a0a0fbd32cd56358559c')
sha256sums_x86_64=('233d78ccfcf4108f7229d27d7f6a546d7ec9b5e59eb5e8e6037324a5d225ead3')
sha256sums_aarch64=('fe01fdb4ea1834c013510f8bf69470ca2f45e8f469ce97318d05435ea2f9d34a')

package() {
  install -Dm755 "drift" "${pkgdir}/usr/bin/drift"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
