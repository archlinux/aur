# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=watgbridge-bin
pkgver=1.13.20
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
sha256sums_x86_64=('bfa858b589f176d18444280e4fff8a08f352131b9a8e796887ad3263ec6db85e')
sha256sums_aarch64=('66f2e7b133e4add8548a0102beae24750c8ae0e9b3533e8287d8f00792c28f12')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/watgbridge"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
