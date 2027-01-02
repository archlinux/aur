# Maintainer: Jakob Gahde <j5lx@fmail.co.uk>

pkgname=perl-mail-jmaptalk
pkgver=0.19
pkgrel=1
pkgdesc="Basic interface to talk to JMAP Servers"
arch=('any')
url="https://metacpan.org/dist/Mail-JMAPTalk"
license=('GPL-1.0-or-later OR Artistic-1.0-Perl')
depends=('perl' 'perl-json')
optdepends=('perl-file-libmagic: for automatic MIME type detection of blobs to be uploaded')
source=("https://www.cpan.org/modules/by-module/Mail/BRONG/Mail-JMAPTalk-${pkgver}.tar.gz")
sha512sums=('eb36e190979d99e204e9f6dd723001356a431d1e6ab03c383a7763b608a6a3f12f7810453791456ee119022b04bcb3372229c8f14e533330650586a677e42702')

build() {
  cd "${srcdir}/Mail-JMAPTalk-${pkgver}"

  perl Makefile.PL NO_PACKLIST=true NO_PERLLOCAL=true
  make
}

check() {
  cd "${srcdir}/Mail-JMAPTalk-${pkgver}"

  make test
}

package() {
  cd "${srcdir}/Mail-JMAPTalk-${pkgver}"

  make install INSTALLDIRS=vendor DESTDIR="${pkgdir}"
}
