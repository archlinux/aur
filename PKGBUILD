# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=homebutler-bin
pkgver=1.12.0
pkgrel=1
pkgdesc="Tells you what changed on your server, only what is worth telling"
arch=('x86_64' 'aarch64')
url="https://github.com/Higangssh/homebutler"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/homebutler_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/homebutler_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('fa7ad11f56c1bfb8d30b118f806949cdfae06f90ab07e6e3824fae689365bef1')
sha256sums_aarch64=('2cd3e4bd5d9f0ce1bd91459702528e7ee786988e27920975b40e36cb1cb8a1d5')

package() {
  install -Dm755 "homebutler" "${pkgdir}/usr/bin/homebutler"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
