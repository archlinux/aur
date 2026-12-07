# Maintainer: agony <27015 at riseup dot net>

pkgname=rbitcoin-bin
pkgver=0.10.2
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
sha256sums_x86_64=('965d6c0f003397b40f8bc63cb62bcf80b55a3aebb044f2954137c5990ca22f5c'
                   'fd957302af18d3440bbb37843d1935b8bfb86c7f79303a47072649d8c9e9d8ff')
sha256sums_aarch64=('1674c13059b3b6a9c77df1afa1a33ed032eeb9cede3e4cba233f5b6d5824bcf7'
                    '8d70042b867e747bd623bf9ce4bd316234d17ad059b7d33886a172873764eba2')

package() {
  install -Dm755 "rbitcoin-node-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/rbitcoin-node"
  install -Dm755 "rbitcoin-cli-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/rbitcoin-cli"
  install -Dm644 "rbitcoin-${pkgver}-LICENSE-MIT" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
}
