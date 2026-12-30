# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sublinkpro-bin
pkgver=1.3.4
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
sha256sums_x86_64=('aa7fdbea017e3f33b976a54a2c47136fcd82ced98942d822d93be76574126cfe')
sha256sums_aarch64=('f66acd6e1034303838e1f339dd313b96fe7510d486518ef2ef252f401807f243')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/sublinkPro"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
