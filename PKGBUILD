# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=econumo-bin
pkgver=1.10.0
pkgrel=1
pkgdesc="Personal and family budgeting app with multi-currency support"
arch=('x86_64' 'aarch64')
url="https://github.com/econumo/econumo"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/econumo/econumo/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/econumo-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/econumo-linux-arm64")
sha256sums=('4b2b4190ca6c35ffeab5904b22dce04805237196e9d381a365bc3c510c01d402')
sha256sums_x86_64=('a5e718d8efe638bb1ce589b2cf564690eff090d6f0643eb94fedff439b8535c6')
sha256sums_aarch64=('b97bff33198f4756890f4d0b3227f02dcbef5fd134634e86fdefc45dcb93642b')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/econumo"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
