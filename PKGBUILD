# Contributor: Mantas Mikulėnas <grawity@gmail.com>
# Contributor: Christian Neukirchen <chneukirchen@gmail.com>
pkgname=knc
pkgver=1.13
pkgrel=1
pkgdesc="kerberised netcat, provides mutually authenticated tunnel"
arch=('i686' 'x86_64')
url="http://oskt.secure-endpoints.com/knc.html"
license=('MIT')
depends=('krb5')
_commit=d6e43356f123faa0ba7261f410c315dea7f8b382 # 1.13
source=("git+https://github.com/elric1/knc.git#commit=$_commit")
sha256sums=('15b288d80c0e85828e2dee3e366b47129f13021a2f3b822cdc8a1d0c9e1afb80')

#pkgver() {
#  cd "$srcdir/knc"
#
#  #git tag -f 1.13 d6e43356f123faa0ba7261f410c315dea7f8b382
#  #git tag -f 1.12 c498ccf95b96a63e495b13434c876481cb824e41
#  #git tag -f 1.10 effa13c08b9aa6e4c10336a3cf118eea289ca14d
#  #git tag -f 1.8 712fc0fb1fc3b9de0200dee9bcdd7f8a1fc1aa78
#  #git describe --tags | sed "s/-/.r/; s/-/./"
#
#  local ver=$({ echo 'changequote([,])dnl'
#                echo 'define(AC_INIT,$2)dnl'
#                grep '^AC_INIT(.*)' configure.ac; } | m4)
#  local rev=$(git rev-list --count HEAD)
#  local git=$(git rev-parse --short HEAD)
#  echo "$ver.r$rev.g$git"
#}

prepare() {
  cd "$srcdir/knc"
  autoreconf -fi
}

build() {
  cd "$srcdir/knc"
  ./configure --prefix=/usr
  make
}

package() {
  cd "$srcdir/knc"
  make DESTDIR="$pkgdir/" install
  install -D -m644 COPYING "$pkgdir/usr/share/licenses/$pkgname/COPYING"

  rm -f "$pkgdir/usr/bin/testknc"
  rm -f "$pkgdir/usr/bin/unit"
  rm -f "$pkgdir/usr/bin/unit-simple"
}

# vim:set ts=2 sw=2 et:
