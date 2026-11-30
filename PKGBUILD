# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tfplan2md-bin
pkgver=1.49.0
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
sha256sums_x86_64=('e8b8591cd1fc10ed493b9f2cc7ac83d32fd956bb664dea2b20069295a2bcfef4')
sha256sums_aarch64=('fa732be1ef3dba588f0314ed44f78552161fa2d00c08929e6d240be43778ac84')

package() {
  install -Dm755 "tfplan2md" "${pkgdir}/usr/bin/tfplan2md"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
