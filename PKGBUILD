# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=maintenant-bin
_pkgname=maintenant
pkgver=1.13.1
pkgrel=1
pkgdesc="Self-hosted monitoring for Docker, Kubernetes and uptime in a single binary"
arch=('x86_64' 'aarch64')
url="https://github.com/kolapsis/maintenant"
license=('Apache-2.0')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/kolapsis/maintenant/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${_dl}/maintenant-v${pkgver}-linux-amd64")
source_aarch64=("${_pkgname}-${pkgver}-aarch64::${_dl}/maintenant-v${pkgver}-linux-arm64")
sha256sums=('cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30')
sha256sums_x86_64=('1efa0cfcf3721113f86b32014bed551e62d9e6e0a7126f072de8c5898dea5dcd')
sha256sums_aarch64=('bb6c26237794b7d7aef2ee6c03a3e7b2ef5101d978f53911fbbf83bfbf313633')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/maintenant"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
