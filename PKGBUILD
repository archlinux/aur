# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=maintenant-bin
_pkgname=maintenant
pkgver=1.15.1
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
sha256sums_x86_64=('ccc4057e2e33f1d39720569ed80093844379f431a656b811cd3e405ad03402e2')
sha256sums_aarch64=('80b47bc14d4bb8aef8860f2a0af3237f52bad4592bd95f55c917ea57c0324d4b')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/maintenant"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
