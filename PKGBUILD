# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=json-repair-bin
pkgver=0.0.22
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
sha256sums_x86_64=('688d58b452af7909559aa1ba15361270970ac61b188aa5cc4fedd2616e595501')
sha256sums_aarch64=('c2d492339772d86a19cbf1ffcffd817de9c08c0a1d1b7b67ef8e97a263d651dc')

package() {
  install -Dm755 "jsonrepair" "${pkgdir}/usr/bin/jsonrepair"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
