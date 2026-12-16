# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=goiabada-bin
pkgver=1.15.0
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
sha256sums_x86_64=('c246b213971d9aecf95798b9a98f8eac2629f546934f874aabbac4710bf25693')
sha256sums_aarch64=('7ed680bd4701422cce717e5069c79019e1cd07d9a0b3b8d47305a0c6aa968277')

package() {
  install -Dm755 "goiabada-authserver" "${pkgdir}/usr/bin/goiabada-authserver"
  install -Dm755 "goiabada-adminconsole" "${pkgdir}/usr/bin/goiabada-adminconsole"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
