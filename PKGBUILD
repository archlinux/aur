# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tfplan2md-bin
pkgver=1.49.1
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
sha256sums_x86_64=('843e3dacd6689d9590b3863f4f8846069c1a4fcb2e8511599280662abe47cf82')
sha256sums_aarch64=('a68adfee7772d808016368daa28a832040cb3546df131b49c5616f679a318ce1')

package() {
  install -Dm755 "tfplan2md" "${pkgdir}/usr/bin/tfplan2md"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
