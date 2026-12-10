# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=railpack-bin
pkgver=0.46.1
pkgrel=1
pkgdesc="Zero-config builder that turns application code into container images"
arch=('x86_64')
url="https://github.com/railwayapp/railpack"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/railpack-v${pkgver}-x86_64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('3430e5a918f53b8a55aa3a9ee7f8265c1438947ecc587bc7491397cf1d372a60')

package() {
  install -Dm755 "railpack" "${pkgdir}/usr/bin/railpack"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
