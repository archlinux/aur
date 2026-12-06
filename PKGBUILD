# Contributor: Ordoban <gabba.head@gmx.de>
# Generator  : CPANPLUS::Dist::Arch 1.32

pkgname='perl-data-faker'
pkgver='0.10'
pkgrel='1'
pkgdesc="Perl extension for generating fake data"
arch=('any')
license=('Artistic-1.0')
options=('!emptydirs')
depends=('perl>=0')
makedepends=()
url='https://metacpan.org/release/Data-Faker'
source=("http://search.cpan.org/CPAN/authors/id/W/WS/WSHELDAHL/Data-Faker-$pkgver.tar.gz")
md5sums=('48792a48730e5f8489e16fd970b413a5')
sha512sums=('5bb0269309867e17a384d86aef4ba83e07647ac96e0018761c2e9c08b805e880a6f25a3cb8a009bdac794fc09d6f46a85d053b0af09ba3c93a02b0d80fcf7b75')
_distdir="Data-Faker-$pkgver"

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
  export LC_TIME=C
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
