# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tfplan2md-bin
pkgver=1.50.0
pkgrel=1
pkgdesc="Convert Terraform plans into readable Markdown"
arch=('x86_64' 'aarch64')
url="https://github.com/oocx/tfplan2md"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/oocx/tfplan2md/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tfplan2md_${pkgver}_linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/tfplan2md_${pkgver}_linux-arm64.tar.gz")
sha256sums=('9f167dc18993c8881ae6bbd9b9b231c9cc2f04a78f6969436a024109387b32c9')
sha256sums_x86_64=('6a7774559ab519f6ba0a5b646c59635f2d02d085f95b827477790deec6af64ef')
sha256sums_aarch64=('1684e090fa093d115727fc0c5e2f5ec52ee9346f72e033d1079fbc00ef34eb2b')

package() {
  install -Dm755 "tfplan2md" "${pkgdir}/usr/bin/tfplan2md"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
