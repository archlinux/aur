# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=watgbridge-bin
pkgver=1.13.17
pkgrel=1
pkgdesc="Bridge WhatsApp chats to Telegram"
arch=('x86_64' 'aarch64')
url="https://github.com/akshettrj/watgbridge"
license=('MIT')
depends=('glibc' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/akshettrj/watgbridge/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/watgbridge_linux_amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/watgbridge_linux_aarch64")
sha256sums=('ac40dfa2090a2a579faaaba3112fb51226c2170af2dd66db211f0358d3815591')
sha256sums_x86_64=('124245f628bdfa9995e10088f1b9660df9b9c25fd26236d5eff0bdf976a11e47')
sha256sums_aarch64=('44a7a885d5a01a72ea7b5589dc3cdd6697a2425f1f6a820387e68d164ca5e8bb')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/watgbridge"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
