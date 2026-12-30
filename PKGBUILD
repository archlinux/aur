# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=quil-bin
pkgver=1.106.0
pkgrel=1
pkgdesc="Terminal multiplexer that restores your workspace across reboots"
arch=('x86_64' 'aarch64')
url="https://github.com/artyomsv/quil"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/quil_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/quil_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('7e47d694b9e6f7f7472c59d1476a4f1960fe91834deb951e33a0bb0d6aa6cb3f')
sha256sums_aarch64=('1604a74efebef5585bf88515ca0106b221b4f44dc294ed7ad46b20921716c374')

package() {
  install -Dm755 "quil" "${pkgdir}/usr/bin/quil"
  install -Dm755 "quild" "${pkgdir}/usr/bin/quild"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
