# Maintainer: Elias Elwyn <a@jthvai.net>

pkgname=perl-text-jscalendar
_dist=Text-JSCalendar
pkgver=0.13
pkgrel=2
pkgdesc='convert between iCalendar and JSCalendar'
license=('Artistic-1.0-Perl OR GPL-1.0-or-later')

url="https://metacpan.org/dist/$_dist"
_author=BRONG
source=("$pkgname-$pkgver.tar.gz::https://cpan.metacpan.org/authors/id/${_author:0:1}/${_author:0:2}/$_author/$_dist-$pkgver.tar.gz")
sha256sums=('e3a9731e698194d8ce1d7a4b62507eae86d7231c69817b671003f113d6190c2f')

arch=(any)
depends=(
  perl
  perl-data-ical
  perl-datetime-timezone
  perl-data-ical-timezone
  perl-datetime-format-iso8601
  perl-datetime-format-ical
  perl-text-levenshteinxs
  'perl-text-vcardfast>=0.13'
  perl-json
  perl-json-xs
  perl-mime-types
)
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
  # WARN: will not work with Cpanel::JSON::XS
  PERL_JSON_BACKEND=JSON::XS make test
}

package() {
  cd "$srcdir/$_dist-$pkgver"
  unset PERL5LIB PERL_LOCAL_LIB_ROOT
  make install INSTALLDIRS=vendor DESTDIR="$pkgdir"
}
