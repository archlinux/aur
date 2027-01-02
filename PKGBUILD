# Maintainer: Jakob Gahde <j5lx@fmail.co.uk>

pkgname=perl-net-caldavtalk
pkgver=0.19
pkgrel=1
pkgdesc="Module to talk CalDAV and give a JSON interface to the data"
arch=('any')
url="https://metacpan.org/dist/Net-CalDAVTalk"
license=('GPL-1.0-or-later OR Artistic-1.0-Perl')
depends=('perl' 'perl-data-ical-timezone' 'perl-datetime-format-ical'
         'perl-datetime-format-iso8601' 'perl-datetime-timezone' 'perl-json'
         'perl-json-xs' 'perl-mime-types' 'perl-net-davtalk'
         'perl-text-jscalendar' 'perl-text-levenshteinxs' 'perl-text-vcardfast')
checkdepends=('perl-test-pod')
source=("https://www.cpan.org/modules/by-module/Net/BRONG/Net-CalDAVTalk-${pkgver}.tar.gz")
sha512sums=('37302b0a60e8fccf8b1e9c08ed3e4d10d245f8164b96d03adee29a2d74bb0c3cc4800c9896ab40433cbbe1d3e9704d7c5da715ff778d17a0fdfd34302edc79e0')

build() {
  cd "${srcdir}/Net-CalDAVTalk-${pkgver}"

  perl Makefile.PL NO_PACKLIST=true NO_PERLLOCAL=true
  make
}

check() {
  cd "${srcdir}/Net-CalDAVTalk-${pkgver}"

  make test
}

package() {
  cd "${srcdir}/Net-CalDAVTalk-${pkgver}"

  make install INSTALLDIRS=vendor DESTDIR="${pkgdir}"
}
