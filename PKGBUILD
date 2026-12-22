# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=buggregator-bin
pkgver=2.22.0
pkgrel=1
pkgdesc="Local debugging server that collects errors, dumps, emails, logs and profiles in one binary"
arch=('x86_64' 'aarch64')
url="https://github.com/buggregator/server"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/buggregator/server/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/buggregator-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/buggregator-linux-arm64")
sha256sums=('33ea533d6f7b831edfe84224e307e4760a84d2f0b133c9e8eee994af0c79c9c2')
sha256sums_x86_64=('302b83fbf86d95ef538a3402aa51815db9b5490dfc0ea9c9dfd5d77f7456c38a')
sha256sums_aarch64=('f2d35b7437473db38bd982659ecfb696e3b3faf263dcd542c6e9afaf601a08d9')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/buggregator"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
