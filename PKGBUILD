# Contributor: Ordoban <gabba.head@gmx.de>
# Generator  : CPANPLUS::Dist::Arch 1.32

pkgname='perl-date-easter'
pkgver='1.29'
pkgrel='1'
pkgdesc="Calculates Easter for any given year"
arch=('any')
license=('Artistic-1.0')
options=('!emptydirs')
depends=('perl>=5.8.3')
makedepends=()
url='https://metacpan.org/release/Date-Easter'
source=("https://cpan.metacpan.org/authors/id/R/RB/RBOW/Date-Easter-$pkgver.tar.gz")
md5sums=('400e234131acd6cb61345a66b36d0d1b')
sha512sums=('107bb4ad83056d774324d35f23b09c13cd118544066552f1e7bb1b58e65d7a9e73d9ac5968539b370790f1049d1d81deebea8e55c6df3eb2ed496061efdd3940')
_distdir="Date-Easter-$pkgver"

build() {
  export PERL_MM_USE_DEFAULT=1 PERL5LIB=""                      \
         PERL_AUTOINSTALL=--skipdeps                            \
         PERL_MM_OPT="INSTALLDIRS=vendor DESTDIR='$pkgdir' NO_PACKLIST=1 NO_PERLLOCAL=1"\
         PERL_MB_OPT="--installdirs vendor --destdir '$pkgdir' --create_packlist 0" \
         MODULEBUILDRC=/dev/null

  cd "$srcdir/$_distdir"
  /usr/bin/perl Makefile.PL
  make
}

check() {
  cd "$srcdir/$_distdir"
  export PERL_MM_USE_DEFAULT=1 PERL5LIB="."
  make test
}

package() {
  cd "$srcdir/$_distdir"
  make install
}

# Local Variables:
# mode: shell-script
# sh-basic-offset: 2
# End:
# vim:set ts=2 sw=2 et:
