# Contributor: Ordoban <gabba.head@gmx.de>
# Generator  : CPANPLUS::Dist::Arch 1.32

pkgname='perl-mojo-sqlite'
pkgver='4.0.0'
pkgrel='1'
pkgdesc="A tiny Mojolicious wrapper for SQLite"
arch=('any')
license=('Artistic-1.0')
options=('!emptydirs')
depends=('perl-dbd-sqlite>=1.68' 'perl-dbi>=1.627' 'perl-mojolicious>=8.03' 'perl-sql-abstract-pg>=1.0' 'perl-uri>=1.69' 'perl-uri-db>=0.15' 'perl>=5.10.1')
makedepends=()
url='https://metacpan.org/release/Mojo-SQLite'
source=("http://search.cpan.org/CPAN/authors/id/D/DB/DBOOK/Mojo-SQLite-v$pkgver.tar.gz")
md5sums=('cad88a6aec68bcbaaedfd2e09e949807')
sha512sums=('645e545b54d2ba2de03dbc0447371eec7baf2f219a1218ce331ed79aa66dcb7d67536a3c4594931b32cd4f1971cae33fc43ddbacb64256f62dfd076d9e158880')
_distdir="Mojo-SQLite-v$pkgver"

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
