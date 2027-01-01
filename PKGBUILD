# Maintainer: <clu@eeviac>

pkgname=montage
pkgver=8.0.1
pkgrel=1
pkgdesc="An astronomical image mosaic engine"
arch=('x86_64')
url="http://montage.ipac.caltech.edu/"
license=('BSD-3-Clause')
depends=(wcslib)
makedepends=()
provides=()
conflicts=()
options=(strip !debug)
source=("https://github.com/Caltech-IPAC/Montage/archive/refs/tags/v${pkgver}.tar.gz")
sha1sums=('2d040a19f4699d730b140cff36571b89e72affc0')

build() {
  cd $srcdir/Montage-${pkgver}
  ./configure --prefix=/usr
  make
}

package() {
  cd $srcdir/Montage-${pkgver}
  
  mkdir -p $pkgdir/usr/bin
  install -Dm755 bin/* $pkgdir/usr/bin

  # Provided by wcslib package...
  # https://archlinux.org/packages/extra/x86_64/wcslib/
  rm $pkgdir/usr/bin/HPXcvt

  # License
  mkdir -p $pkgdir/usr/share/licenses/$pkgname
  install -Dm644 LICENSE $pkgdir/usr/share/licenses/$pkgname/LICENSE

  # Find docs at:
  # http://montage.ipac.caltech.edu/docs/
  # Github info:
  # https://github.com/Caltech-IPAC/Montage
}
