# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=writui-bin
pkgver=0.21.0
pkgrel=1
pkgdesc="Markdown writing app for the terminal with local, encrypted storage"
arch=('x86_64' 'aarch64')
url="https://github.com/aakashns/writui"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/aakashns/writui/v${pkgver}/LICENSE.txt")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/writui-linux-x86_64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/writui-linux-arm64")
sha256sums=('961f447c67e147312cbe18969f1e2aa143e447337d8e7c0e934263b06acb4fd7')
sha256sums_x86_64=('4b4482371467422d3435c188c120493884ca5da774e629a3b68cd4aa41e76508')
sha256sums_aarch64=('bffab09a22c60fde3cbb71b9e3d2db4e03f2c5c1d2d2baa142324b61629791dc')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/writui"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
