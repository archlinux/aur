# Contributor: Ordoban <gabba.head@gmx.de>
# Generator  : CPANPLUS::Dist::Arch 1.32

pkgname='perl-ppr'
pkgver='0.001010'
pkgrel='1'
pkgdesc="Pattern-based Perl Recognizer"
arch=('any')
license=('Artistic-1.0')
options=('!emptydirs')
depends=('perl>=5.010')
makedepends=()
url='https://metacpan.org/release/PPR'
source=("http://search.cpan.org/CPAN/authors/id/D/DC/DCONWAY/PPR-$pkgver.tar.gz")
md5sums=('e7d479b484ab1d85aa25deec8d1dbf71')
sha512sums=('014f99dd2b01fbcfe7aa4e6432ef0d08bd433a39d6fac5c2d359f1ed71ee3c169b168e460b7236685bbac0adb867b83c763609afd9fe1478f1431526bd0d231d')
_distdir="PPR-$pkgver"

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
