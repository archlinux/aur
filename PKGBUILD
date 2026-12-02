# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=edgevpn-bin
pkgver=0.37.3
pkgrel=1
pkgdesc="sailboat: The immutable, decentralized, statically built p2p VPN without any central server and automatic discovery! Create decentralized introspectable tunnels over p2p with shared tokens"
arch=('x86_64' 'aarch64')
url="https://github.com/mudler/edgevpn"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/edgevpn-v${pkgver}-Linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/edgevpn-v${pkgver}-Linux-arm64.tar.gz")
sha256sums_x86_64=('32e74afe7a526c376bb84f602272ac02815d4c1c0028da6d86a8e6d8aeaeb1cb')
sha256sums_aarch64=('558cb2b01cd89da3bea3d901790d50a30cd40aaad90bb8c000b132d521252da6')

package() {
  install -Dm755 "edgevpn" "${pkgdir}/usr/bin/edgevpn"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
