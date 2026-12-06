# Maintainer: baldric <jamesdanielsouth [at] gmail [dot] com>

pkgname=ttf-binary-clock-mono
pkgver=0.7.2
pkgrel=1
pkgdesc='A family of monospace fonts that represent numbers as columns of dots in base 2'
arch=('any')
url='https://github.com/jamessouth/binary-clock-mono'
license=('OFL-1.1')
source=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/ttf-binary-clock-mono-${pkgver}.tar.gz")
b2sums=('07116c3fd4ec9bbbd6c2cb080e58bef19e3cb71c990ab42d7cb5ba957962b00994f50aec87529b1fdd5234d1a7cc38fb59814c3ba944e30a3fc3f7cbe4150f6d')
package() {
  install -Dm644 "${srcdir}"/ttf/*.ttf -t "${pkgdir}/usr/share/fonts/TTF/"
  install -Dm644 "${srcdir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}

