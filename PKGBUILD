# Maintainer: baldric <jamesdanielsouth [at] gmail [dot] com>

pkgname=ttf-binary-clock
pkgver=0.6.2
pkgrel=1
pkgdesc='A family of monospace fonts that represent numbers as columns of dots in base 2'
arch=('any')
url='https://github.com/jamessouth/binary-clock'
license=('OFL-1.1')
source=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/ttf-binary-clock-${pkgver}.tar.gz")
b2sums=('ae278021f54ec584581757a08a8d0666a09fdbfe9c82ec26cb25a61df52e87ae98fdba15d036bbb0703eb5b0b3ed9541bbccdada791444bfe88ae6ef8963c5e5')
package() {
  install -Dm644 "${srcdir}"/ttf/*.ttf -t "${pkgdir}/usr/share/fonts/TTF/"
  install -Dm644 "${srcdir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}

