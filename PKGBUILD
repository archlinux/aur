# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=compozy-bin
pkgver=0.8.20
pkgrel=1
pkgdesc="An operating system for AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/compozy/compozy"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/compozy_linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/compozy_linux_arm64.tar.gz")
sha256sums_x86_64=('0a53f8f81234e8ad0142bac81f27718dccc5d76f5aa13304bfaf6668ba8cf96b')
sha256sums_aarch64=('18089e778faa913360ffb5bd3233d86d6c6f745c2d681e9ae9a920bf5aff1d0b')

package() {
  install -Dm755 "compozy" "${pkgdir}/usr/bin/compozy"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
