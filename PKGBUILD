# Maintainer: czyt <czytcn@gmail.com>
pkgname=snout-bin
pkgver=0.8.2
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
sha256sums_x86_64=('c3d36cb050ba5cf64d866cdf178a85e8a96fbbcb2bf6891043254f9055be87e4')
sha256sums_aarch64=('02febfbd20148a3a4fd5465f5241956df4a54267f90b14bf79e32b74ff40d9e4')

package() {
  install -Dm755 "${srcdir}/snout-${pkgver}-linux-${CARCH}" "${pkgdir}/usr/bin/snout"
  install -dm755 "${pkgdir}/usr/share/snout"
  printf '%s\n' 'pacman' > "${pkgdir}/usr/share/snout/package-managed"
  chmod 644 "${pkgdir}/usr/share/snout/package-managed"
}
