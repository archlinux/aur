# Contributor: Ordoban <gabba.head@gmx.de>
# Generator  : CPANPLUS::Dist::Arch 1.32

pkgname='perl-future-queue'
pkgver='0.52'
pkgrel='1'
pkgdesc="a FIFO queue of values that uses Futures"
arch=('any')
license=('Artistic-1.0')
options=('!emptydirs')
depends=('perl-future>=0' 'perl>=5.014')
makedepends=()
url='https://metacpan.org/release/Future-Queue'
source=("http://search.cpan.org/CPAN/authors/id/P/PE/PEVANS/Future-Queue-$pkgver.tar.gz")
md5sums=('c8925d01f4005f7a3d3453f5ce0383dc')
sha512sums=('d7b0f41a37367d2afc86044eda9902380ec08d82d6d7bc8cb27260325dd3e7b245207ebd1d13a944af80af595484a727839ad62e5b4cf69346c3e95e4abac859')
_distdir="Future-Queue-$pkgver"

build() {
  export PERL_MM_USE_DEFAULT=1 PERL5LIB=""                      \
         PERL_AUTOINSTALL=--skipdeps                            \
         PERL_MM_OPT="INSTALLDIRS=vendor DESTDIR='$pkgdir' NO_PACKLIST=1 NO_PERLLOCAL=1"\
         PERL_MB_OPT="--installdirs vendor --destdir '$pkgdir' --create_packlist 0" \
         MODULEBUILDRC=/dev/null

  cd "$srcdir/$_distdir"
   /usr/bin/perl Build.PL \
    --installdirs vendor \
    --create_packlist 0
   /usr/bin/perl Build
}

check() {
  cd "$srcdir/$_distdir"
  export PERL_MM_USE_DEFAULT=1 PERL5LIB="."
  /usr/bin/perl Build test
}

package() {
  cd "$srcdir/$_distdir"
  /usr/bin/perl Build install
}

# Local Variables:
# mode: shell-script
# sh-basic-offset: 2
# End:
# vim:set ts=2 sw=2 et:
