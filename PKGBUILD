# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gnd-bin
_pkgname=gnd
pkgver=0.45.0
pkgrel=1
pkgdesc="Graph Node Dev CLI, a Rust replacement for graph-cli for subgraph development"
arch=('x86_64' 'aarch64')
url="https://github.com/graphprotocol/graph-node"
license=('Apache-2.0 OR MIT')
depends=('glibc' 'libgcc')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE-APACHE::https://raw.githubusercontent.com/graphprotocol/graph-node/v${pkgver}/LICENSE-APACHE"
        "${_pkgname}-${pkgver}-LICENSE-MIT::https://raw.githubusercontent.com/graphprotocol/graph-node/v${pkgver}/LICENSE-MIT")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.gz::${_dl}/gnd-linux-x86_64.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.gz::${_dl}/gnd-linux-aarch64.gz")
sha256sums=('8c4eb24b8fca9fd11d31832e0fe23c483160d3599d033ceb054dacc63354971d'
            '17e61ada4f4920a675dab050e68e172db40b48c198fbe96ba55f1470e20b5050')
sha256sums_x86_64=('c9387e68c839f7262187f204f673275f71e2c67b63b2ab2a1217ac515f965c2d')
sha256sums_aarch64=('2e8b6e388da9f1bfbd42c394880f6789ce568d1a76e1542d72050e83834a0ab8')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/gnd"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE-APACHE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE-MIT" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
}
