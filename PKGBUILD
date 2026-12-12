# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

pkgname=arprec
pkgver=2.2.19
pkgrel=1
pkgdesc="Arbitrary precision floating-point arithmetic library for C++ and Fortran 90, with the mathtool interactive toolkit"
arch=('x86_64')
url="https://github.com/BL-highprecision/ARPREC"
license=('BSD-3-Clause-LBNL')
depends=('glibc'
         'libgcc'
         'libstdc++'
         'libgfortran'
         'libquadmath'
         'qd')
makedepends=('gcc-fortran')
_sha512=97cf090398aa169e31711077efd26dc6da1f62291ab37b241b133634838bdd44743f85b86b861a3be18d2696ae9132afb6cd1871502bedb9cc17dfb63fde2632
source=("$pkgname-$pkgver.tar.gz::https://src.fedoraproject.org/repo/pkgs/$pkgname/$pkgname-$pkgver.tar.gz/sha512/$_sha512/$pkgname-$pkgver.tar.gz"
        "$pkgname-LICENSE.md::https://raw.githubusercontent.com/BL-highprecision/ARPREC/v2.2.20/LICENSE.md")
sha256sums=('c0d1143bd9659a2996f25898912c0ba48bd0dba38c7bb4ae8ea406c257f6184e'
            'e13abfc7765829577357f092cefc760f1fa0ba6830297b86af0af8588e430dc0')

prepare() {
  cd "$pkgname"
  # Generate the data of all three quadrature routines of mathtool (Gaussian, error function and tanh-sinh) instead of tanh-sinh only
  sed -i 's/parameter (nquadopt = 1)/parameter (nquadopt = 3)/' toolkit/mathinit.f
  # Read the mathtool data files from /usr/share/arprec instead of the current directory
  sed -i "s,file = '\(const\|quadgs\|quaderf\|quadts\)\.dat',file = '/usr/share/arprec/\1.dat'," toolkit/mathtool.f
  # Put a character back only after a successful read, since C++11 putback clears eofbit and makes reading numbers that end the input, like "10", fail
  sed -i 's/s\.putback(ch);/if (s) s.putback(ch);/' src/read.cpp
  autoreconf -fi
}

build() {
  cd "$pkgname"
  ./configure --prefix=/usr --enable-shared --disable-static --enable-qd --enable-fortran
  make
  make toolkit
  cd toolkit
  ./mathinit
}

check() {
  cd "$pkgname"
  make check
}

package() {
  cd "$pkgname"
  make DESTDIR="$pkgdir" install
  install -d "$pkgdir"/usr/bin
  ./libtool --mode=install install -m755 toolkit/mathinit "$pkgdir"/usr/bin/arprec-mathinit
  ./libtool --mode=install install -m755 toolkit/mathtool "$pkgdir"/usr/bin/arprec-mathtool
  install -Dm644 toolkit/*.dat -t "$pkgdir"/usr/share/$pkgname/
  install -Dm644 COPYING -t "$pkgdir"/usr/share/licenses/$pkgname/
  install -Dm644 "$srcdir"/$pkgname-LICENSE.md "$pkgdir"/usr/share/licenses/$pkgname/LICENSE.md
}
