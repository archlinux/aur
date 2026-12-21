# Maintainer: Elias Elwyn <a@jthvai.net>

pkgname=perl-date-leapyear
_dist=Date-Leapyear
pkgver=1.76
pkgrel=1
pkgdesc='Is a particular year a leap year?'
license=('Artistic-1.0-Perl OR GPL-1.0-or-later')

url="https://metacpan.org/release/$_dist"
source=("$pkgname-$pkgver.tar.gz::https://cpan.metacpan.org/authors/id/R/RB/RBOW/$_dist-$pkgver.tar.gz")
sha256sums=('00cbdf2f668342e400f034e87649e7882f1d51aee49d1c7f1d4d40c1d342356c')

arch=(any)
depends=(perl)
options=('!emptydirs')

build() {
  cd "$srcdir/$_dist-$pkgver"
  unset PERL_MM_OPT PERL5LIB PERL_LOCAL_LIB_ROOT
  export PERL_MM_USE_DEFAULT=1 PERL_AUTOINSTALL=--skipdeps
  /usr/bin/perl Makefile.PL NO_PACKLIST=1 NO_PERLLOCAL=1
  make
}

check() {
  cd "$srcdir/$_dist-$pkgver"
  unset PERL5LIB PERL_LOCAL_LIB_ROOT
  make test
}

package() {
  cd "$srcdir/$_dist-$pkgver"
  unset PERL5LIB PERL_LOCAL_LIB_ROOT
  make install INSTALLDIRS=vendor DESTDIR="$pkgdir"
}
