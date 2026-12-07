# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=thanks-stars-bin
pkgver=0.10.1
pkgrel=1
pkgdesc="Star the GitHub repositories of your project's dependencies"
arch=('x86_64')
url="https://github.com/kenzo-pj/thanks-stars"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/thanks-stars-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('acc030c24fa57b20d0c29b636ad69ad3d31f3976804c3e108e7fa63036a40bc3')

package() {
  install -Dm755 "thanks-stars-x86_64-unknown-linux-gnu/thanks-stars" "${pkgdir}/usr/bin/thanks-stars"
  install -Dm644 "thanks-stars-x86_64-unknown-linux-gnu/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "thanks-stars-x86_64-unknown-linux-gnu/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
