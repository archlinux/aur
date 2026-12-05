# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rusty-kaspa-bin
_pkgname=rusty-kaspa
pkgver=2.1.0
pkgrel=1
pkgdesc="Kaspa full node (kaspad), wallet and stratum bridge"
arch=('x86_64')
url="https://github.com/kaspanet/rusty-kaspa"
license=('ISC')
provides=("${_pkgname}" 'kaspad')
conflicts=("${_pkgname}" 'kaspad')
options=('!strip' '!debug')
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/kaspanet/rusty-kaspa/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.zip::${url}/releases/download/v${pkgver}/rusty-kaspa-v${pkgver}-linux-amd64.zip")
sha256sums=('fb06b99a835c4cdade7f2f180fd87c0198d552cf1e0cd14c34716411b009a92f')
sha256sums_x86_64=('5ba61c05c013a4856491a8a17666fa73f7bd2aecbfed8affe8ffdc077361dad8')

package() {
  install -Dm755 bin/kaspad bin/kaspa-wallet bin/stratum-bridge bin/rothschild -t "${pkgdir}/usr/bin"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
