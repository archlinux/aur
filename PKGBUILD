# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=goiabada-bin
pkgver=1.17.0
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
sha256sums_x86_64=('13191bf639cbcdef0f81b8261b91a89060a14e1fc1b6c2f19cc070aea35104ff')
sha256sums_aarch64=('4a2ff1285d7f03a626cd44f93281e1543536d5f6ed19df0e8464a264d71c7b77')

package() {
  install -Dm755 "goiabada-authserver" "${pkgdir}/usr/bin/goiabada-authserver"
  install -Dm755 "goiabada-adminconsole" "${pkgdir}/usr/bin/goiabada-adminconsole"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
