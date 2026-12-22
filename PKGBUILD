# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=homebutler-bin
pkgver=1.16.0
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
sha256sums_x86_64=('43194fbea2ccce331693d6fe03636b6815131164903f377b0864f921c115efb9')
sha256sums_aarch64=('36d185bfaaed62061573e8c85efa351897314d4a7ab111df2fd8b34252f59b58')

package() {
  install -Dm755 "homebutler" "${pkgdir}/usr/bin/homebutler"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
