# Maintainer:  Courtney Swagar <distorto@member.fsf.org>
# Generator  : CPANPLUS::Dist::Arch 1.32

pkgname='perl-sql-abstract-xs'
pkgver='1.02'
pkgrel='1'
pkgdesc="Very fast SQL generation"
arch=('i686' 'x86_64')
license=('Artistic-2.0' 'GPL-1.0-or-later')
options=('!emptydirs')
depends=('perl>=5.016')
makedepends=()
url='https://metacpan.org/release/SQL-Abstract-XS'
source=("http://search.cpan.org/CPAN/authors/id/S/SR/SRI/SQL-Abstract-XS-${pkgver}.tar.gz")
md5sums=('cb09d6b1e6e1cf315eb269a4007f6a94')
sha512sums=('0861eac6705284f622f1b6b106b0e66843beb9d9f94d809f8f3689831750dcb8e58de68ee38b5cd3300d4dcdecfa55f46ef4dc3d48ac2e3d1e5d821159f6d307')
_distdir="SQL-Abstract-XS-${pkgver}"

build() {
  ( export PERL_MM_USE_DEFAULT=1 PERL5LIB=""                 \
      PERL_AUTOINSTALL=--skipdeps                            \
      PERL_MM_OPT="INSTALLDIRS=vendor DESTDIR='$pkgdir'"     \
      PERL_MB_OPT="--installdirs vendor --destdir '$pkgdir'" \
      MODULEBUILDRC=/dev/null

    cd "$srcdir/$_distdir"
    /usr/bin/perl Makefile.PL
    make
  )
}

check() {
  cd "$srcdir/$_distdir"
  ( export PERL_MM_USE_DEFAULT=1 PERL5LIB=""
    make test
  )
}

package() {
  cd "$srcdir/$_distdir"
  make install
  find "$pkgdir" -name .packlist -o -name perllocal.pod -delete
}

# Local Variables:
# mode: shell-script
# sh-basic-offset: 2
# End:
# vim:set ts=2 sw=2 et:
