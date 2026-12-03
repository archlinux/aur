# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kw1281test-bin
pkgver=1.0.11
pkgrel=1
pkgdesc="Test tool for the VW KW1281 diagnostic protocol"
arch=('x86_64' 'aarch64')
url="https://github.com/gmenounos/kw1281test"
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/gmenounos/kw1281test/v${pkgver}/LICENSE.txt")
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/kw1281test_${pkgver}_Linux-x64.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::${_dl}/kw1281test_${pkgver}_Linux-Arm64.zip")
sha256sums=('6643da0f8a3756988ad9505e8ad972376bc4a86acc570bdee6eb9cd0ad6a90cf')
sha256sums_x86_64=('6dfbd300bbf264094903fc1f9d3e457117e8e292218c1fe5193575cfc6f87081')
sha256sums_aarch64=('16db3125b8beecf2a37fee9e3120fefe4f0a93116527bcf1f97a3a7b1e9da41b')

package() {
  install -Dm755 "kw1281test" "${pkgdir}/usr/bin/kw1281test"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
