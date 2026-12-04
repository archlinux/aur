# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=siftool-bin
pkgver=2.25.0
pkgrel=1
pkgdesc="Singularity Image Format (SIF) reference implementation (siftool)"
arch=('x86_64' 'aarch64')
url="https://github.com/apptainer/sif"
license=('BSD-3-Clause')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/sif_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/sif_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('a2a154288930c348faef2ac0fce05942acd0070b7528105e4d25ad5b246ff714')
sha256sums_aarch64=('4bb55599bf0de0f56e471c8681df7efe043b6ebc3b7466e20ed6b8a4ec7f80ca')

package() {
  install -Dm755 "siftool" "${pkgdir}/usr/bin/siftool"
  install -Dm644 "LICENSE.md" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
