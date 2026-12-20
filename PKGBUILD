# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=bruin-bin
pkgver=0.11.860
pkgrel=1
pkgdesc="Build data pipelines with SQL and Python, ingest data from different sources, add quality checks, and build end-to-end flows"
arch=('x86_64' 'aarch64')
url="https://github.com/bruin-data/bruin"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/bruin_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/bruin_Linux_arm64.tar.gz")
sha256sums_x86_64=('09bfd7b003b6816d16d8e965b154387e2463e88734f95efd53ff2abeccf92169')
sha256sums_aarch64=('9f248fb2b20ff7f4d5d3b78e0d4d5534924b92f2a82b50a48e549aab3d946890')

package() {
  install -Dm755 "bruin" "${pkgdir}/usr/bin/bruin"
  install -Dm644 "LICENSE.md" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
