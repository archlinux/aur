pkgname=hyperledger-fabric2-bin
pkgver=2.5.17
pkgrel=1
pkgdesc="Enterprise-grade permissioned distributed ledger framework (binary release)"
arch=('x86_64')
url="https://github.com/hyperledger/fabric"
license=('Apache')
depends=('glibc')
provides=("hyperledger-fabric=${pkgver}")
conflicts=('hyperledger-fabric' 'hyperledger-fabric-bin')
options=('!strip')
source=("https://github.com/hyperledger/fabric/releases/download/v${pkgver}/hyperledger-fabric-linux-amd64-${pkgver}.tar.gz")
sha256sums=('a02488a6c08992f841f0b100c3654fb71f234a9daff67a3bb476fa3b6d59221c')

package() {
  local _bins=(
    configtxgen
    configtxlator
    cryptogen
    discover
    ledgerutil
    orderer
    osnadmin
    peer
  )

  install -d "${pkgdir}/usr/bin"
  for _bin in "${_bins[@]}"; do
    install -m755 "${srcdir}/bin/${_bin}" "${pkgdir}/usr/bin/${_bin}"
  done
}
