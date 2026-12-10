# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=buggregator-bin
pkgver=2.21.0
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
sha256sums_x86_64=('c33cee076208fee95398a59cb2788c1b819a298c826568c21989d9e18a1a3d1c')
sha256sums_aarch64=('d2820eaa7734a3e66b755d06f4b443b88f986fd365177dce17924a09684ec779')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/buggregator"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
