# Maintainer: Jakob Gahde <j5lx@fmail.co.uk>

pkgname=perl-text-vcardfast
pkgver=0.17
pkgrel=1
pkgdesc="Perl extension for very fast parsing of VCards"
arch=('x86_64')
url="https://metacpan.org/dist/Text-VCardFast"
license=('GPL-1.0-or-later OR Artistic-1.0-Perl')
depends=('perl' 'perl-json-xs' 'glibc')
checkdepends=('perl-file-map')
source=("https://www.cpan.org/modules/by-module/Text/BRONG/Text-VCardFast-${pkgver}.tar.gz")
sha512sums=('e9478f54ba28438dbeb25555d81f27473d9a8277fc4c7a249f50b787879e89626d35239c724cd9ffe5465efa6a5e6544a335cb4b92a745a729385f9d1605c73f')

build() {
  cd "${srcdir}/Text-VCardFast-${pkgver}"

  perl Makefile.PL NO_PACKLIST=true NO_PERLLOCAL=true
  make
}

check() {
  cd "${srcdir}/Text-VCardFast-${pkgver}"

  # It may be desirable to disable TEST_HUGE
  # when building on a memory-constrained system
  make test TEST_HUGE=1
}

package() {
  cd "${srcdir}/Text-VCardFast-${pkgver}"

  make install INSTALLDIRS=vendor DESTDIR="${pkgdir}"
}
