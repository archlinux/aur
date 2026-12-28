# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=keen-code-bin
pkgver=0.81.0
pkgrel=1
pkgdesc="Context-aware terminal coding agent"
arch=('x86_64' 'aarch64')
url="https://github.com/mochow13/keen-code"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/keen_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/keen_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('5b24912eaf31a5f956b7d128a5bfe754d409ba72d36a71d02abab94c8d5fd07a')
sha256sums_aarch64=('17926a6d2936e9999a53072604b9b90f27cded7d1b13cfe6751d675847be5325')

package() {
  install -Dm755 "keen" "${pkgdir}/usr/bin/keen"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
