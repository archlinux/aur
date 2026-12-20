# Maintainer: Giovanni Harting <539@idlegandalf.com>

pkgname=perl-filehandle-unget
_dist=FileHandle-Unget
pkgver=0.1703
pkgrel=1
pkgdesc='FileHandle which supports multi-byte unget'
arch=(any)
url="https://metacpan.org/dist/$_dist"
license=(GPL-2.0-only)
depends=(perl)
options=(!emptydirs)
source=("$pkgname-$pkgver.tar.gz::https://cpan.metacpan.org/authors/id/D/DC/DCOPPIT/$_dist-$pkgver.tar.gz")
b2sums=('f7d4a3a5ad5940cb4eda2af31228e419e588251077d31cc24193fc9173780134a49e907b590792b6dbbbc8b661634c3c1d0950cde52840e9e2e517fe7c794264')

build() {
  cd $_dist-$pkgver
  unset PERL5LIB PERL_MM_OPT PERL_LOCAL_LIB_ROOT
  export PERL_MM_USE_DEFAULT=1 PERL_AUTOINSTALL=--skipdeps
  /usr/bin/perl Makefile.PL
  make
}

check() {
  cd $_dist-$pkgver
  unset PERL5LIB PERL_MM_OPT PERL_LOCAL_LIB_ROOT
  export PERL_MM_USE_DEFAULT=1
  make test
}

package() {
  cd $_dist-$pkgver
  unset PERL5LIB PERL_MM_OPT PERL_LOCAL_LIB_ROOT
  make install INSTALLDIRS=vendor DESTDIR="$pkgdir"
}

# vim:set ts=2 sw=2 et:
