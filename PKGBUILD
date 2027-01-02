# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=lazytrivy-bin
pkgver=1.4.5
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
sha256sums_x86_64=('f4b4c5de0ffe5d45810738521b144d948640ca81f215e61a595d0aabb27a4c9a')
sha256sums_aarch64=('08e5ed0af737e5e2999aa830b4f3ae2525b9333efd1b7f0123e8913c4a57c56c')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/lazytrivy"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
