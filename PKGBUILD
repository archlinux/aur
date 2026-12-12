# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=homebutler-bin
pkgver=1.12.1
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
sha256sums_x86_64=('8f014f00d5847703ecd6971d41e1bd72d4fac26d918b550d447a60786429b8b8')
sha256sums_aarch64=('213c1e05668ceabe892b3f5fdafd7685e48c98e13c8d92b116ddef935fca68e3')

package() {
  install -Dm755 "homebutler" "${pkgdir}/usr/bin/homebutler"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
