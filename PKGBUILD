# Maintainer: Jakob Gahde <j5lx@fmail.co.uk>

pkgname=perl-net-davtalk
pkgver=0.26
pkgrel=1
pkgdesc="Interface to talk to DAV servers"
arch=('any')
url="https://metacpan.org/dist/Net-DAVTalk"
license=('GPL-1.0-or-later OR Artistic-1.0-Perl')
depends=('perl' 'perl-datetime-format-iso8601' 'perl-json' 'perl-json-xs'
         'perl-tie-datauuid' 'perl-uri' 'perl-xml-fast' 'perl-xml-spice')
checkdepends=('perl-test-pod' 'perl-test-pod-coverage')
source=("https://www.cpan.org/modules/by-module/Net/BRONG/Net-DAVTalk-${pkgver}.tar.gz")
sha512sums=('370cc17cb23c7b6b543e2bdb048b0518f969fe3c267bf4e0faf875bb8c0d11cd7b114dce1fc2fbf348d25830115085e0ced204c3c358e66e0fd97400978f0f69')

build() {
  cd "${srcdir}/Net-DAVTalk-${pkgver}"

  perl Makefile.PL NO_PACKLIST=true NO_PERLLOCAL=true
  make
}

check() {
  cd "${srcdir}/Net-DAVTalk-${pkgver}"

  make test
}

package() {
  cd "${srcdir}/Net-DAVTalk-${pkgver}"

  make install INSTALLDIRS=vendor DESTDIR="${pkgdir}"
}
