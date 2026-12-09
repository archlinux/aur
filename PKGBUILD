# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=file.d-bin
pkgver=0.90.0
pkgrel=1
pkgdesc="Fast tool for building data pipelines that read, process and output events"
arch=('x86_64' 'aarch64')
url="https://github.com/ozontech/file.d"
license=('BSD-3-Clause')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/file.d_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/file.d_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('617c33f8f2d778c5b7824fb4014ffe13eb84472d01b44af69fcb52d696ff16ff')
sha256sums_aarch64=('5cb3a277a21f6c960101ad21af916b96fbce38e5e3f6befeabc8110c0d740a79')

package() {
  install -Dm755 "file.d" "${pkgdir}/usr/bin/file.d"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
