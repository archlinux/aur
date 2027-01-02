# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cloudemu-bin
pkgver=2.18.0
pkgrel=1
pkgdesc="Local cloud provider simulator"
arch=('x86_64' 'aarch64')
url="https://github.com/stackshy/cloudemu"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/cloudemu_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cloudemu_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('ce0f5ec6c3fdf6da0d1e6f1aa07b4ed8b3dcb75790fae91cf7e7f242e5043045')
sha256sums_aarch64=('73cb2dfd72acce8a67b30fdc0ddf1d1fb80a5dd2564a599837dcd96f201ecfc1')

package() {
  install -Dm755 "cloudemu" "${pkgdir}/usr/bin/cloudemu"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
