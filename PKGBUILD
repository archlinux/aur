# Maintainer: agony <27015 at riseup dot net>

pkgname=rbitcoin-bin
pkgver=0.10.4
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
sha256sums_x86_64=('f9c13455af876bd0a8a71defb4c7880f743f5c30ba65f0ccde8bb2f6f10d297d'
                   '4656c373dcdbe7877c367dcc403282469301b5501a2a178cdb0a8061fd9bcdad')
sha256sums_aarch64=('a3b3109b608fa937f92f2545b5a77f40e23046479fc0af3fe371adffa1b7fd05'
                    '27be5415658298bc0776261971e38f6c0adf3acc0ce5a49c4734ba16b5c2e811')

package() {
  install -Dm755 "rbitcoin-node-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/rbitcoin-node"
  install -Dm755 "rbitcoin-cli-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/rbitcoin-cli"
  install -Dm644 "rbitcoin-${pkgver}-LICENSE-MIT" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
}
