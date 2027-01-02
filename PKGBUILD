# Maintainer: Jakob Gahde <j5lx@fmail.co.uk>

pkgname=perl-net-carddavtalk
pkgver=0.14
pkgrel=1
pkgdesc="A library for talking to CardDAV servers"
arch=('any')
url="https://metacpan.org/dist/Net-CardDAVTalk"
license=('GPL-1.0-or-later OR Artistic-1.0-Perl')
depends=('perl' 'perl-timedate' 'perl-file-mmagic' 'perl-list-moreutils'
         'perl-list-pairwise' 'perl-net-davtalk' 'perl-text-jscontact'
         'perl-text-vcardfast' 'perl-xml-spice')
checkdepends=('perl-test-pod')
source=("https://www.cpan.org/modules/by-module/Net/BRONG/Net-CardDAVTalk-${pkgver}.tar.gz")
sha512sums=('1d834eaae4e26350dba1fbe1e65ea88f1a8c5d7cb746797d1bcaedde7ff67d9a4082b79a3c3620ff58b388c70ae36a541cd49532f439cb630a81def76f68aef4')

build() {
  cd "${srcdir}/Net-CardDAVTalk-${pkgver}"

  perl Makefile.PL NO_PACKLIST=true NO_PERLLOCAL=true
  make
}

check() {
  cd "${srcdir}/Net-CardDAVTalk-${pkgver}"

  make test
}

package() {
  cd "${srcdir}/Net-CardDAVTalk-${pkgver}"

  make install INSTALLDIRS=vendor DESTDIR="${pkgdir}"
}
