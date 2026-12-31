# Maintainer: ilovemikael <itsmeguys2247 at gmail dot com>
pkgname=assogiate
pkgver=0.2.1
pkgrel=1
pkgdesc="Editor for the file types database"
arch=('i686' 'x86_64')
url="http://www.kdau.com/projects/assogiate/"
license=('GPLv2+')
depends=('gcc-libs' 'gnome-vfsmm' 'gtkmm' 'glibmm' 'libxml++2.6')
optdepends=('gnome-doc-utils: for building documentation')
source=("assogiate-0.2.1.tar.bz2")
b2sums=('5b2e656eb9b1f77b73e4b736c748c45aac0be6102cc497139e8f11df38caa7874a02fd04e064e057465c2309876e9ea3a6fa5bff7164c4f3c59933f5b9b6cbb0')

prepare() {
  cd "$pkgname-$pkgver"
  autoreconf -vif
}

build() {
  cd "$pkgname-$pkgver"
  # CXXFLAGS="${CXXFLAGS/2c/14}"
  ./configure --prefix=/usr # --disable-nls
  make
}

package() {
  cd "$pkgname-$pkgver"
  make DESTDIR="$pkgdir" install
}
