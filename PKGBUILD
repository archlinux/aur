# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=palpo-bin
pkgver=0.7.0
pkgrel=1
pkgdesc="Matrix homeserver"
arch=('x86_64')
url="https://github.com/palpo-im/palpo"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'postgresql-libs')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/palpo-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('52c7b7630a2f0c3a83d9afa7a484878e99a1acb1bb0ac7382ff5423f86a5a30a')

package() {
  install -Dm755 "palpo" "${pkgdir}/usr/bin/palpo"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
