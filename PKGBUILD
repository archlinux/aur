# Maintainer: czyt <czytcn@gmail.com>
pkgname=snout-bin
pkgver=0.6.1
pkgrel=1
pkgdesc="Rime input method init and update tool with Wanxiang, Ice, Frost, and Mint support"
arch=('x86_64' 'aarch64')
url="https://github.com/ca-x/snout"
license=('MIT')
depends=()
provides=('snout')
conflicts=('snout')
options=('!strip' '!debug')
source_x86_64=("snout-${pkgver}-linux-x86_64::${url}/releases/download/v${pkgver}/snout-v${pkgver}-linux-x86_64")
source_aarch64=("snout-${pkgver}-linux-aarch64::${url}/releases/download/v${pkgver}/snout-v${pkgver}-linux-aarch64")
sha256sums_x86_64=('382f8749944de9a7afa099220f24cda4ec3abf525bcbfd9053a75253ec183c93')
sha256sums_aarch64=('c6652302806968e33d6cf12bf7b19487b82c84986b605ad34a02c8664e3097f8')

package() {
  install -Dm755 "${srcdir}/snout-${pkgver}-linux-${CARCH}" "${pkgdir}/usr/bin/snout"
  install -dm755 "${pkgdir}/usr/share/snout"
  printf '%s\n' 'pacman' > "${pkgdir}/usr/share/snout/package-managed"
  chmod 644 "${pkgdir}/usr/share/snout/package-managed"
}
