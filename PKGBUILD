pkgname=exabayes
pkgver=1.5.1
pkgrel=9
pkgdesc="software package for Bayesian tree inference https://doi.org/10.1093/molbev/msu236"
arch=('x86_64')
url="https://cme.h-its.org/exelixis/web/software/exabayes/"
depends=('libgcc' 'libstdc++')
makedepends=('make' 'gcc' 'autoconf' 'autoconf-archive')
license=('GPL')
source=("https://cme.h-its.org/exelixis/resource/download/software/exabayes-${pkgver}.tar.gz"
	"gcc13.patch")
md5sums=('d7382116cd38cd094a8484f05f7fdcf6'
         'de9fd294cb24d7030ba6b35a3a4ecb76')

prepare(){
  cd $pkgname-$pkgver
  patch -p1 < $srcdir/gcc13.patch
  sed -i '1i #include <cstdint>' src/comm/RemoteComm.hpp
}

build() {
  cd "${pkgname}-$pkgver"
  autoreconf -vfi
  ./configure --prefix=/usr
  make
}

package() {
  cd "${pkgname}-$pkgver"
  make DESTDIR=$pkgdir install
}

