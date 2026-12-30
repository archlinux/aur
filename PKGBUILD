# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=lazytrivy-bin
pkgver=1.4.3
pkgrel=1
pkgdesc="TUI for Trivy vulnerability scanning"
arch=('x86_64' 'aarch64')
url="https://github.com/owenrumney/lazytrivy"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/owenrumney/lazytrivy/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/lazytrivy-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/lazytrivy-linux-arm64")
sha256sums=('2b254cb4d9ffc0206152d3448f7782af2cc71faee98f3aaeebfa21b8ca1af243')
sha256sums_x86_64=('efdbfda82850d5b042da6d4ec487176f8318722458ec4e0c31809f22bff46ceb')
sha256sums_aarch64=('b65cd5235bde95bfb37c60841bb41ccc93b1710aa050bafeea85bd76be863feb')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/lazytrivy"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
