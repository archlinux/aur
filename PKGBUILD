# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=lltsv-bin
pkgver=0.7.0
pkgrel=1
pkgdesc="List specified keys of LTSV (Labeled Tab Separated Values)"
arch=('x86_64')
url="https://github.com/sonots/lltsv"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/sonots/lltsv/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/lltsv_linux_amd64")
sha256sums=('ebbe44b4806a15af856f8db5ee446608855c2fcc44001e2ca7ab23ce159a6db4')
sha256sums_x86_64=('204ef53412f0b056a25404a4506191e73661e3c16f069b0687688cd1f6ec53b9')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/lltsv"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
