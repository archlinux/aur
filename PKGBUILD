# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=edgevpn-bin
pkgver=0.37.7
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
sha256sums_x86_64=('476ce26efaf5b8ea025df4ccb76d715c1e7a497c0c7d630c3108dbbffcd37bf9')
sha256sums_aarch64=('290d493f2e079535b36379e1af03bf48f06ef79081ee412ae631a1c20e09b0a7')

package() {
  install -Dm755 "edgevpn" "${pkgdir}/usr/bin/edgevpn"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
