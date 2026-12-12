# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ch-ui-bin
pkgver=2.34.1
pkgrel=1
pkgdesc="Self-hosted web interface for ClickHouse"
arch=('x86_64' 'aarch64')
url="https://github.com/caioricciuti/ch-ui"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/caioricciuti/ch-ui/v${pkgver}/LICENSE.md")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/ch-ui-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/ch-ui-linux-arm64")
sha256sums=('f8334209415bdab2f5d7da244532dfe6e04dd587bbaa0829c63e3d144ec76f66')
sha256sums_x86_64=('b86e58eb8b24c7bea5a53fb89c0f8566afb6cc2af129446f2c13ed1e79495afa')
sha256sums_aarch64=('e20ee080b24aa9ef780e84bcf7a3b8b10f8d1e5d35326a8efe30c246a59f0f6d')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/ch-ui"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
