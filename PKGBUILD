# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=edgevpn-bin
pkgver=0.37.4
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
sha256sums_x86_64=('684df91b964fffd04bc505c76ddb812570184a28b6d3ae396d6f846590b580e6')
sha256sums_aarch64=('c45fa250bda54aedf1a5690782deb0e7747f0dce1adf1d5164530dc4a5c70bae')

package() {
  install -Dm755 "edgevpn" "${pkgdir}/usr/bin/edgevpn"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
