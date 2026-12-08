# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=wrapperr-bin
pkgver=3.4.0
pkgrel=1
pkgdesc="Summarize Plex statistics for a period in a web page"
arch=('x86_64' 'aarch64')
url="https://github.com/aunefyren/wrapperr"
license=('GPL-3.0-only')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/aunefyren/wrapperr/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/wrapperr--linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/wrapperr--linux-arm64.tar.gz")
sha256sums=('3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('392738f3140f396ef7260e890102412f67a2a5282d535cdb3c77ccc9ffa71fdf')
sha256sums_aarch64=('83f10f1c960ba3ef88d458e3114b6fa89b81f5edf171504c12d643fb814860c6')

package() {
  install -Dm755 "wrapperr" "${pkgdir}/usr/bin/wrapperr"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
