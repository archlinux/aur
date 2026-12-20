# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tfstate-lookup-bin
pkgver=1.13.0
pkgrel=1
pkgdesc="Look up resource attributes in Terraform state"
arch=('x86_64' 'aarch64')
url="https://github.com/fujiwara/tfstate-lookup"
license=('MPL-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tfstate-lookup_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/tfstate-lookup_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('ee71ee627e75a7d66a43d01c5fbaf0cbc3831f74dca284bcd0a2aef530fcfa42')
sha256sums_aarch64=('242ef61519e3ddea3e718ad5381c05af5c58567cf1a0e8c773ba5022d72593a0')

package() {
  install -Dm755 "tfstate-lookup" "${pkgdir}/usr/bin/tfstate-lookup"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
