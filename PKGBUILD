# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=json-repair-bin
pkgver=0.0.21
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
sha256sums_x86_64=('b0ecf7a84ce64021399395b887692c75eaa12e08fc80b2388d6e6a37809928d9')
sha256sums_aarch64=('ac3d78ad12c5eac231eca0302748eeef6191d96d019e0e0701e517c8330edd32')

package() {
  install -Dm755 "jsonrepair" "${pkgdir}/usr/bin/jsonrepair"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
