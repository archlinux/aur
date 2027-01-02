# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=unspeech-bin
pkgver=0.1.24
pkgrel=1
pkgdesc="Unified proxy for text-to-speech services"
arch=('x86_64' 'aarch64')
url="https://github.com/moeru-ai/unspeech"
license=('AGPL-3.0-only')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/unspeech_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/unspeech_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('9805ac85fb6154bbf2828519a758d70760db0f974487a4730235c0d168bc3049')
sha256sums_aarch64=('d1ebc5e0d467c8ed1ef7eefe4eec61ae7f4273a4ceb1163d81bec81807d230aa')

package() {
  install -Dm755 "unspeech" "${pkgdir}/usr/bin/unspeech"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
