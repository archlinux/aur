# Maintainer: Yusuf Aktepe <yusuf@yusufaktepe.com>
# Contributor: whiteman808 <whiteman808@paraboletancza.org>
# Contributor: Andrew Sun <adsun701@gmail.com>
# Contributor: Eric Le Lay <contact@elelay.fr>

pkgname=ansifilter
pkgver=2.25
pkgrel=2
pkgdesc="remove or convert ANSI codes to another format"
arch=('i686' 'x86_64' 'pentium4' 'i486' 'aarch64')
url="https://gitlab.com/saalen/ansifilter"
license=('GPL3')
depends=('glibc' 'libgcc' 'libstdc++')
options=(!debug)
source=("https://gitlab.com/saalen/ansifilter/-/archive/${pkgver}/${pkgname}-${pkgver}.tar.bz2")
sha256sums=('0983063e7897014105c6e6f9b86bfd465578facf9f8ddb63909d55bdb5285604')

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  make all
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  make DESTDIR="${pkgdir}" install
  rm "${pkgdir}/usr/share/doc/ansifilter/COPYING" \
     "${pkgdir}/usr/share/doc/ansifilter/INSTALL"
}
