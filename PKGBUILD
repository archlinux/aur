# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=json-repair-bin
pkgver=0.0.23
pkgrel=1
pkgdesc="Repair malformed JSON from LLMs"
arch=('x86_64' 'aarch64')
url="https://github.com/RealAlexandreAI/json-repair"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/jsonrepair_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/jsonrepair_Linux_arm64.tar.gz")
sha256sums_x86_64=('6d54d862c22e2c9e003ae590e8cf9a90bc3765bc73342a80666f01cf546d083c')
sha256sums_aarch64=('e39fdfcc78e0249bb9e0243604c422b5e6773477884d8a1b3ef1404d1a52f09b')

package() {
  install -Dm755 "jsonrepair" "${pkgdir}/usr/bin/jsonrepair"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
