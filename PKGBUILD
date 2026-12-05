# Maintainer: baldric <jamesdanielsouth [at] gmail [dot] com>

pkgname=ttf-binary-clock-mono
pkgver=0.6.5
pkgrel=1
pkgdesc='A family of monospace fonts that represent numbers as columns of dots in base 2'
arch=('any')
url='https://github.com/jamessouth/binary-clock-mono'
license=('OFL-1.1')
source=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/ttf-binary-clock-mono-${pkgver}.tar.gz")
b2sums=('bac8899893b80a5dc2913d19ffe9949c1628d1e238f4ed2961c4942c7843787cf6070313c07d35139600312b0577ca035f2dbf887ae99674ae0627bc63a081ba')
package() {
  install -Dm644 "${srcdir}"/ttf/*.ttf -t "${pkgdir}/usr/share/fonts/TTF/"
  install -Dm644 "${srcdir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}

