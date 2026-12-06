# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=devtui-bin
pkgver=0.36.0
pkgrel=1
pkgdesc="Collection of developer tools in one TUI"
arch=('x86_64' 'aarch64')
url="https://github.com/skatkov/devtui"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/devtui_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/devtui_Linux_arm64.tar.gz")
sha256sums_x86_64=('032430c743e0829d8a6537e59eee1ea8ff145b3a5cafb310d3b2a918d01d3e46')
sha256sums_aarch64=('634041fc8f0ed21d4741bbecc082e855049483ce4999429d351f8b64d7cbefb0')

package() {
  install -Dm755 "devtui" "${pkgdir}/usr/bin/devtui"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
