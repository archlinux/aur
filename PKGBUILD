# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=goplaces-bin
pkgver=0.5.4
pkgrel=1
pkgdesc="Google Places command-line client"
arch=('x86_64' 'aarch64')
url="https://github.com/openclaw/goplaces"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/openclaw/goplaces/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/goplaces_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/goplaces_${pkgver}_linux_arm64.tar.gz")
sha256sums=('14293556b79940745123d0160c71d27ed0e9fe9b8a848093f3ed78f4853caafe')
sha256sums_x86_64=('b7bad50c3191a085723a63d06d8b66464197c0f5994c40d528e32462c2ad0ee6')
sha256sums_aarch64=('c8115dbfb72fcf4c6658b23deaa2391d0ede7e91d3f250e465ae2f546e312e8d')

package() {
  install -Dm755 "./goplaces" "${pkgdir}/usr/bin/goplaces"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
