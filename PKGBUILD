#
# PKGBUILD: vcd
#
# Maintainer: uffe Jakobsen <_uffe_-at-_uffe_-_dot_-_org>
#

pkgname=vcd
pkgver=261226
pkgrel=1
pkgdesc="VCD file (Value Change Dump) command line viewer"
arch=("i686" "x86_64")
url="https://github.com/yne/vcd"
license=("MIT")
depends=("glibc")
#
source=(
        https://github.com/yne/${pkgname}/archive/${pkgver}.tar.gz
       )

#
sha256sums=("64ddebda3983f626438ed252b2ba4025d283886c98291e2c4208a105be9a644d")


#
prepare()
{
  cd "${srcdir}/${pkgname}-${pkgver}"

  #patch
}

#
build()
{
  cd "${srcdir}/${pkgname}-${pkgver}"

  make
}

#
package()
{
  cd "${srcdir}/${pkgname}-${pkgver}"

  make DESTDIR="${pkgdir}" install
  install -D -m 0644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

#
# EOF
#
