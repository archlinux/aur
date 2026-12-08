# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sbomqs-bin
_pkgname=sbomqs
pkgver=2.1.4
pkgrel=1
pkgdesc="SBOM quality and compliance scoring tool"
arch=('x86_64' 'aarch64')
url="https://github.com/interlynk-io/sbomqs"
license=('Apache-2.0')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/sbomqs_${pkgver}_Linux_x86_64.tar.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/sbomqs_${pkgver}_Linux_arm64.tar.gz")
sha256sums_x86_64=('74ad56c6cef4e2ddf301fde9e4700c14d4163e4cbb64a8263b3694ff8686698c')
sha256sums_aarch64=('03040e3790f00049aafe3f0926a38e16b6b853720ef8c238b67a574415bbb549')

package() {
  install -Dm755 sbomqs "${pkgdir}/usr/bin/sbomqs"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
