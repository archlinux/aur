# Maintainer: baldric <jamesdanielsouth [at] gmail [dot] com>

pkgname=ttf-binary-clock-mono
pkgver=1.0.0
pkgrel=1
pkgdesc='A family of monospace fonts that represent numbers as columns of dots in base 2'
arch=('any')
url='https://github.com/jamessouth/binary-clock-mono'
license=('OFL-1.1')
source=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/ttf-binary-clock-mono-${pkgver}.tar.gz")
b2sums=('2d3aae32b8aaf2184f96a5d0582338dc5ea10ac380aa167e5e2a394dd7a281e7889ce18b0af10e2fbe7d928f2e03b57f5251eb571481b6e42b22c46c997467ac')
package() {
  install -Dm644 "${srcdir}"/ttf/*.ttf -t "${pkgdir}/usr/share/fonts/TTF/"
  install -Dm644 "${srcdir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}

