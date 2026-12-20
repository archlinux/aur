# Maintainer: Giovanni Harting <539@idlegandalf.com>
# Contributor: John D Jones III <j[nospace]n[nospace]b[nospace]e[nospace]k[nospace]1972 -_AT_- the domain name google offers a mail service at ending in dot com>

pkgname=perl-mail-mbox-messageparser
_dist=Mail-Mbox-MessageParser
pkgver=1.5302
pkgrel=1
pkgdesc='A fast and simple mbox folder reader'
arch=(any)
license=(GPL-2.0-only)
options=(!emptydirs)
depends=(perl)
optdepends=('lzip: read lzip-compressed mailboxes')
url="https://metacpan.org/dist/$_dist"
source=("$pkgname-$pkgver.tar.gz::https://cpan.metacpan.org/authors/id/D/DC/DCOPPIT/$_dist-$pkgver.tar.gz")
b2sums=('aff05d4a81ed9ff84be069a8e34bda2f9f61507c8f01851fcab1def37c892c9b7f7b9e4fe2c8a94e5399313a2075943cb3241584230ea344989d6138a2f7f86a')

build() {
  cd $_dist-$pkgver
  unset PERL5LIB PERL_MM_OPT PERL_LOCAL_LIB_ROOT
  export PERL_MM_USE_DEFAULT=1 PERL_AUTOINSTALL=--skipdeps
  /usr/bin/perl Makefile.PL
  make
}

check() {
  cd $_dist-$pkgver
  unset PERL5LIB PERL_MM_OPT PERL_LOCAL_LIB_ROOT
  export PERL_MM_USE_DEFAULT=1
  make test
}

package() {
  cd $_dist-$pkgver
  unset PERL5LIB PERL_MM_OPT PERL_LOCAL_LIB_ROOT
  make install INSTALLDIRS=vendor DESTDIR="$pkgdir"
}

# vim:set ts=2 sw=2 et:
