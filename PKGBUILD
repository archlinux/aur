# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sublinkpro-bin
pkgver=1.3.2
pkgrel=1
pkgdesc="| TG JS | Go+React UI Modern Proxy Subscription Manager | Smart Tags Speed Test Relays Monitor TG Bot JS Scripts"
arch=('x86_64' 'aarch64')
url="https://github.com/ZeroDeng01/sublinkPro"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/ZeroDeng01/sublinkPro/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/sublinkPro-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/sublinkPro-linux-arm64")
sha256sums=('79606777cec1236109fbef32b8429336e2e92b6fce78359f9ef941ef8ca49fe6')
sha256sums_x86_64=('625d9d64850dd5da4224bb603b2c0476dc5af2333e47182a299a42de7b06dfca')
sha256sums_aarch64=('9c439a35a0556fd25a88cf6c01fc9f8375a581b0a2050875ff96369c0db667a0')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/sublinkPro"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
