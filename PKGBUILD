# Maintainer: agony <27015 at riseup dot net>

pkgname=rbitcoin-bin
pkgver=0.10.1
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
sha256sums_x86_64=('50a32314eb0b310087f3a076acb65b3215e74a20baf29b905e58b6269b79be65'
                   'd12fdf06cb4ed4f7b7a970b1913e33358b53d0ea23106573215c3517d87faa71')
sha256sums_aarch64=('301b23ac2be57189c837bb0e301447520d2ac6ab6add65bd74d3dec08f2e0b1d'
                    'ba62532ab9b60e651ccdf5ec616f830e96a88c2b312dd21a7feda9f7675fa22b')

package() {
  install -Dm755 "rbitcoin-node-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/rbitcoin-node"
  install -Dm755 "rbitcoin-cli-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/rbitcoin-cli"
  install -Dm644 "rbitcoin-${pkgver}-LICENSE-MIT" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
}
