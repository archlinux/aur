# Maintainer: agony <27015 at riseup dot net>

pkgname=rbitcoin-bin
pkgver=0.11.0
pkgrel=1
pkgdesc='Bitcoin full node with a relational archive, pure-Rust consensus and Electrum (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/rbitcoin-org/rbitcoin'
license=('MIT OR Apache-2.0')
provides=("rbitcoin=${pkgver}")
conflicts=('rbitcoin')
_release="${url}/releases/download/v${pkgver}"
source=("rbitcoin-${pkgver}-LICENSE-MIT::https://raw.githubusercontent.com/rbitcoin-org/rbitcoin/v${pkgver}/LICENSE-MIT")
source_x86_64=("rbitcoin-node-${pkgver}-x86_64::${_release}/rbitcoin-node-x86_64-linux"
               "rbitcoin-cli-${pkgver}-x86_64::${_release}/rbitcoin-cli-x86_64-linux")
source_aarch64=("rbitcoin-node-${pkgver}-aarch64::${_release}/rbitcoin-node-aarch64-linux"
                "rbitcoin-cli-${pkgver}-aarch64::${_release}/rbitcoin-cli-aarch64-linux")
sha256sums=('5271ec10e88487a5637dd41fd3d18dd4969eec4f90f77fd44169772bdcfa6215')
sha256sums_x86_64=('bf5cab4a32f8a9de794828555e8d8f16df1afdd8108db2245e687ae41ca4f525'
                   '59fe601538c3eb01488f7fa64a420e6ed32af598fbb598b3852ee5e29f2b5b13')
sha256sums_aarch64=('3e69a2b1161975317e61a39f5cc3072a098c9344ab4bb93d9199a749493caac8'
                    '81d1b4a814d93c94475907db7e5e924436c7e2ad6d62ee4e5eae5b47773d9613')

package() {
  install -Dm755 "rbitcoin-node-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/rbitcoin-node"
  install -Dm755 "rbitcoin-cli-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/rbitcoin-cli"
  install -Dm644 "rbitcoin-${pkgver}-LICENSE-MIT" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
}
