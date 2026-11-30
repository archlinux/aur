# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=outl-bin
pkgver=0.13.8
pkgrel=1
pkgdesc="Local-first outliner"
arch=('x86_64' 'aarch64')
url="https://github.com/outlmd/outl"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/outl-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/outl-linux-arm64.tar.gz")
sha256sums_x86_64=('acd1fc789ddb5141e650469aa2842cc558231da98f3e37868852eb64073a584e')
sha256sums_aarch64=('3a48674fd3b3f5b614671d81a28d9bdf101f50cfc70d370d35e1087a8f45570b')

package() {
  install -Dm755 "outl" "${pkgdir}/usr/bin/outl"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
