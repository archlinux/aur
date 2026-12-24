# Maintainer:  Andrew O'Neill <andrew at haunted dot sh>
# Contributor: Jeff Parent <jecxjo@sdf.lonestar.org>

pkgname=ddwarf
pkgver=0.83
pkgrel=5
pkgdesc='Digger Dwarf is a console-based Gopher client'
license=('GPL-3.0-only')
arch=('i686' 'x86_64')
depends=('ncurses')
makedepends=('freebasic')
url="https://mateusz.viste.fr/software/${pkgname}"
source=("${url}/${pkgname}083-src.zip"
        "${pkgname}.patch")
sha256sums=('03b6acdd16bcc44bf36e38ba8aab5fa21509703422c0c0b9c8cd466dadcee5a5'
            '4ee68f17b46fa6d31d7d7f525a9f7635267bd7e1f837b5962a955b0e44dae313')

prepare() {
  cd "${srcdir}"

  patch -p1 -i "${srcdir}/${pkgname}.patch"
}

build() {
  cd "${srcdir}/chisock"
  fbc *.bas -mt -lib -x libchisock.a

  cd "${srcdir}"
  cp chisock/libchisock.a .
  fbc -mt ddwarf.bas
}

package() {
  install -Dm755 "${srcdir}/ddwarf" "${pkgdir}/usr/bin/${pkgname}"
}
