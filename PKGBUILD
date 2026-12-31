# Maintainer: Danilo Luvizotto <danilo dot luvizotto at gmail dot com>
# based on BOSL PKGBUILD by helsotainer <helsotainer at gmail dot com>
pkgname=openscad-bosl2-git
_name=BOSL2
pkgver=r6168.e3d33174
pkgrel=1
pkgdesc="BOSL2 library for OpenSCAD"
arch=('any')
url='https://github.com/revarbat/BOSL2'
license=('BSD 2-Clause')
makedepends=('git')
source=(git+https://github.com/revarbat/BOSL2.git)

md5sums=('SKIP')

pkgver() {
    cd "${_name}"
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

package() {
  cd "${srcdir}/${_name}"

  install -D -m644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  mkdir -p "${pkgdir}/usr/share/openscad/libraries/"
  cp -r "${srcdir}"/* "${pkgdir}/usr/share/openscad/libraries/"
}

# vim:set ts=2 sw=2 et:
