# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ogcode-bin
pkgver=0.69.0
pkgrel=1
pkgdesc="Local-first AI teammate and agent environment"
arch=('x86_64' 'aarch64')
url="https://github.com/prasenjeet-symon/ogcode"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ogcode_${pkgver}_linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ogcode_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('b4e1f371374fa1bd366e4e2fab088b894059ab93ba6b8d3c4ed274d49ac0ecaf')
sha256sums_aarch64=('a24ae77802d22ba1a7aca19daafc60e892015653683a314eec8448580f27e960')

package() {
  install -Dm755 "ogcode" "${pkgdir}/usr/bin/ogcode"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
