# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ch-ui-bin
pkgver=2.35.0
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
sha256sums_x86_64=('58418d377abebee5d11be4d2587e75f2bcff7964f379fd3f747bab55cbc7388e')
sha256sums_aarch64=('98dc569779b85dee640561e98b5a20e643a0a61e8006f208f4fb8fced8492de4')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/ch-ui"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
