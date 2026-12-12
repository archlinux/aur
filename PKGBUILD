# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=siftool-bin
pkgver=2.26.0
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
sha256sums_x86_64=('ec4e9b0a4b840f286845a73b5c70f9ff4fbb8498698788cb7322180f2e1c32fd')
sha256sums_aarch64=('d7a2c2bc1e7290c4fb787cbfc8e164b5990841f0cf014262b4fc010b7c00c1b7')

package() {
  install -Dm755 "siftool" "${pkgdir}/usr/bin/siftool"
  install -Dm644 "LICENSE.md" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
