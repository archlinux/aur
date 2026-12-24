# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tfplan2md-bin
pkgver=1.54.4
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
sha256sums_x86_64=('5f1a402c90f1b7002e250ec35366c38fc6c0b1acf07f53727c27638a4024c632')
sha256sums_aarch64=('fa73ec08fbeaec188ffa64fc3b4107a334d70e8f97734e5a50e7a9b7f2b87b23')

package() {
  install -Dm755 "tfplan2md" "${pkgdir}/usr/bin/tfplan2md"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
