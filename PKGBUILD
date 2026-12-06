# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=goiabada-bin
pkgver=1.13.0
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
sha256sums_x86_64=('b403a0963bc4cbfff157587f67c5dcc8e981c09529fedb179de4b2d2be91fe60')
sha256sums_aarch64=('ca92d72e98a97c2a80e625ff2d322ef57ed0f41290911dd9a8df5028d55d11ba')

package() {
  install -Dm755 "goiabada-authserver" "${pkgdir}/usr/bin/goiabada-authserver"
  install -Dm755 "goiabada-adminconsole" "${pkgdir}/usr/bin/goiabada-adminconsole"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
