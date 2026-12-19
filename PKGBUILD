# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ccdiff
pkgver=0.35
pkgrel=1
pkgdesc="Coloured diff that also marks the changed characters within a line"
arch=('any')
url="https://metacpan.org/dist/App-ccdiff"
license=('Artistic-2.0')
depends=('perl' 'perl-algorithm-diff')
checkdepends=('perl-capture-tiny')
options=('!emptydirs')
source=("https://cpan.metacpan.org/authors/id/H/HM/HMBRAND/App-ccdiff-${pkgver}.tgz")
sha256sums=('8bbf8e72023f50ded1bd4dc169fd0e4c052363eab795f98b9342d7e99b6caafc')

build() {
  cd "App-ccdiff-${pkgver}"
  unset PERL5LIB PERL_MM_OPT PERL_MB_OPT PERL_LOCAL_LIB_ROOT
  export PERL_MM_USE_DEFAULT=1
  perl Makefile.PL INSTALLDIRS=vendor NO_PACKLIST=1 NO_PERLLOCAL=1
  make
}

check() {
  cd "App-ccdiff-${pkgver}"
  unset PERL5LIB
  make test
}

package() {
  cd "App-ccdiff-${pkgver}"
  make DESTDIR="${pkgdir}" install
}
