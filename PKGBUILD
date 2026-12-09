# Maintainer:  Rod Kay <rodakay5 at gmail dot com>
# Contributor: Julian Leyh <julian@vgai.de>

pkgname=ahven
pkgver=2.9
pkgrel=3
pkgdesc="A simple unit test framework for the Ada programming language."

arch=(x86_64)
url=https://www.ahven-framework.com
license=(ISC)

depends=(gcc-ada)
makedepends=(gprbuild python-sphinx)

source=(https://www.ahven-framework.com/releases/ahven-2.9.tar.gz)
sha256sums=(35187a3833c2fe62710f47e5bde3ee1c32fd964bcedf2ca65c3f324e82a8a1fa)


_ada_flags()
{
  # makepkg's CFLAGS without the C-only format warnings, for the Ada compiler. Comfignat already takes CFLAGS and
  # LDFLAGS from the environment, but ADAFLAGS was empty, so the library was built without optimisation.
  #
  local _flags="${CFLAGS//-Wformat}"
  echo "${_flags//-Werror=format-security}"
}


build()
{
  cd $srcdir/$pkgname-$pkgver
  
  ADAFLAGS="$(_ada_flags)" make prefix=/usr
  
  # The docs' output goes to log files, so show their ends if the build fails.
  #
  make prefix=/usr docs           \
       1> build_docs-warnings.log \
       2> build_docs-errors.log   \
    || { tail -n 40 build_docs-warnings.log build_docs-errors.log; false; }
}


check() 
{
  cd $srcdir/$pkgname-$pkgver
  
  ADAFLAGS="$(_ada_flags)" make check     # The same flags, or the library is rebuilt without them.
}


package() 
{
  cd $srcdir/$pkgname-$pkgver
  
  make DESTDIR=$pkgdir install

  # Install the license.
  #
  install -D -m644     \
     "LICENSE.txt"     \
     "$pkgdir/usr/share/licenses/$pkgname/LICENSE.txt"
}