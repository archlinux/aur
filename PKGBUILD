# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=taladb-bin
pkgver=0.14.0
pkgrel=1
pkgdesc="Embedded vector and document database for local-first AI applications"
arch=('x86_64')
url="https://github.com/taladb/taladb"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/taladb/taladb/v${pkgver}/LICENSE-APACHE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/taladb-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('58e11a20b7b3739f069c4705e9d7d5bd5cb9d34805572c8c6e996658f7f49ef4')
sha256sums_x86_64=('7355dfe96f4cf0c9528d02458f5b45d85b7d1746da65045ad1bade6db35e371e')

package() {
  install -Dm755 "taladb" "${pkgdir}/usr/bin/taladb"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
