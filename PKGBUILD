# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rusty-kaspa-bin
_pkgname=rusty-kaspa
pkgver=2.3.0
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
sha256sums_x86_64=('f5a1c54264bf7f663c71e3bb015b0224f4f02a19df6ef85f19fae68272c0752a')

package() {
  install -Dm755 bin/kaspad bin/kaspa-wallet bin/stratum-bridge bin/rothschild -t "${pkgdir}/usr/bin"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
