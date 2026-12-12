# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tokenrouter-bin
pkgver=0.9.0
pkgrel=1
pkgdesc="tokenrouter is the next generation llm gateway"
arch=('x86_64' 'aarch64')
url="https://github.com/TokenFlux/TokenRouter"
license=('LGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tokenrouter_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/tokenrouter_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('eb19215e15ab755e82215bb4d7c7e804ad18984854af7aa5518aef766feaa60f')
sha256sums_aarch64=('07b4f9b394a72970d13d5a9069ef3b00e4093c19121c911bf49d84ef3246a031')

package() {
  install -Dm755 "tokenrouter" "${pkgdir}/usr/bin/tokenrouter"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
