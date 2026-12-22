# Maintainer: Simon Wilper <sxw@chronowerks.de>
pkgname=unit-convert
pkgver=2.3.0
pkgrel=1
pkgdesc="Qt Unit Conversion Tool"
url="https://www.chronowerks.de/unit-convert/"
arch=('x86_64')
license=('LGPL2')
depends=('qt6-base' 'qt6-declarative')
source=("https://www.chronowerks.de/${pkgname}/${pkgname}-${pkgver}.tar.gz")
 
build() {
  make
}
 
package() {
  install -d -m755 ${pkgdir}/usr/share/${pkgname}/
  install -d -m755 ${pkgdir}/usr/bin/
  install -m755 ${pkgname} ${pkgdir}/usr/bin/${pkgname}
  install -m644 ${pkgname}.rcc ${pkgdir}/usr/share/${pkgname}/${pkgname}.rcc
}
sha256sums=('7b7e201ef43acb1f3d2b66fa58aadd80fc3c436b8bc05cc705d3870b9f60993f')
