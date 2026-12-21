# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=goiabada-bin
pkgver=1.18.0
pkgrel=1
pkgdesc="OAuth2 and OpenID Connect server"
arch=('x86_64' 'aarch64')
url="https://github.com/leodip/goiabada"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/leodip/goiabada/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/goiabada-${pkgver}-linux-amd64.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::${_dl}/goiabada-${pkgver}-linux-arm64.zip")
sha256sums=('d51f2335903ef820bcbbe3cb34f94cd53344eccb9328dd349e8f26fac804ae1d')
sha256sums_x86_64=('e4d6e1ee45a00e715fbc3c3fca9d81bed0a6df7d48982317b45bdea9dc309696')
sha256sums_aarch64=('73cef5c1bf66feb9f71de93b8f179bac1277729e16543e8fd1d247a91eac538a')

package() {
  install -Dm755 "goiabada-authserver" "${pkgdir}/usr/bin/goiabada-authserver"
  install -Dm755 "goiabada-adminconsole" "${pkgdir}/usr/bin/goiabada-adminconsole"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
