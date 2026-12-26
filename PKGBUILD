# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=outl-bin
pkgver=0.15.0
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
sha256sums_x86_64=('9bad040b8c2000c822a8cc8c5b50324004b60aaef3054f282de96603acd27a75')
sha256sums_aarch64=('8b0a2e0d3a2db2cb9576a6b3250d80fc4d2cc43599b4a55e29cefb2772dacfd7')

package() {
  install -Dm755 "outl" "${pkgdir}/usr/bin/outl"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
