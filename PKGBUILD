# Maintainer: baldric <jamesdanielsouth [at] gmail [dot] com>

pkgname=ttf-binary-clock
pkgver=0.4.9
pkgrel=1
pkgdesc='A family of monospace fonts that represent numbers as columns of dots in base 2'
arch=('any')
url='https://github.com/jamessouth/binary-clock'
license=('OFL-1.1')
source=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/ttf-binary-clock-${pkgver}.tar.gz")
b2sums=('13f5b9b3b1f3108a6d862ed28d436f8a74f26d5e4019516440dc4548c40999d3102fd9eb0c88405d2debb8b2f6f52ef1f7bb1848ce7786c6dbf1f419b2cded47')
package() {
  install -Dm644 "${srcdir}"/ttf/*.ttf -t "${pkgdir}/usr/share/fonts/TTF/"
  install -Dm644 "${srcdir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}

