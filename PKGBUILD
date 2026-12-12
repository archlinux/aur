# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=future-os-bin
pkgver=2.2.0
pkgrel=1
pkgdesc="AI agent for the terminal and beyond"
arch=('x86_64' 'aarch64')
url="https://github.com/futuregene/future-os"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/futuregene/future-os/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/FutureOS_${pkgver}_linux_x86_64-cli.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/FutureOS_${pkgver}_linux_aarch64-cli.tar.gz")
sha256sums=('b20ef48ed582c0f4b39c29f81217fedfb0fd836c7bd7448eccf28fb27a2e786d')
sha256sums_x86_64=('899c5e1469f60d86188b5bd30c8b3b5a71981fc3784313ba4eacb7b036a64876')
sha256sums_aarch64=('c170515d3a0793614f6bd51c95032c1c4d54e9c3d68d1b0e48c83742487b8403')

package() {
  install -Dm755 "future" "${pkgdir}/usr/bin/future"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
