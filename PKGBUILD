#
# Maintainer: Uffe Jakobsen
#

pkgname=tcpview
pkgver=3.4.1
pkgrel=1
pkgdesc='Graphical network connections viewer for Linux'
arch=('x86_64')
url='https://github.com/chipmunk-sm/tcpview'
license=('GPL-3.0-only')
depends=('qt6-base' 'hicolor-icon-theme' "glibc" "libgcc" "libstdc++" "util-linux-libs")
makedepends=('qt6-base')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/chipmunk-sm/tcpview/archive/${pkgver}.tar.gz")
sha256sums=('502db6ed581650fe98800c8b97140275f883ba421d49f205cee38e40c4cfe04d')

prepare()
{
  cd "${pkgname}-${pkgver}"

  #sed -i "21a#include <string>" source/cportservicenames.h
}

build()
{
  cd "${pkgname}-${pkgver}"

  rm -rf _build.out
  mkdir _build.out
  cd _build.out
  qmake6 PREFIX=/usr ..
  make
}

package()
{
  cd "${pkgname}-${pkgver}/_build.out"

  install -Dm755 tcpview "${pkgdir}/usr/bin/tcpview"
  install -Dm644 ../data/tcpview.desktop -t "${pkgdir}/usr/share/applications"
  install -Dm644 ../data/tcpview.svg -t "${pkgdir}/usr/share/icons/hicolor/scalable/apps"
}

#
# EOF
#
# vim:set ts=2 sw=2 et:
