# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=unspeech-bin
pkgver=0.1.23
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
sha256sums_x86_64=('faeb4c2166c19e9b2898aeef99aa9b8f705ad7d93aa20fc7306895f1efd58857')
sha256sums_aarch64=('06defb5e26b682b6240100ef6aa68928d6facbb25e5c745b87793d9d90556949')

package() {
  install -Dm755 "unspeech" "${pkgdir}/usr/bin/unspeech"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
