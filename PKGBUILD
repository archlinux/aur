# Maintainer: ryoskzypu <ryoskzypu@proton.me>
# Contributor: Brian Bidulock <bidulock@openss7.org>
# Contributor: Eduardo Reveles <me@osiux.ws>

_author=RURBAN
_dist=Net-Ping
pkgname=perl-${_dist@L}
pkgver=2.78
pkgrel=1
pkgdesc='check a remote host for reachability'
arch=('any')
url=https://metacpan.org/dist/$_dist
license=('Artistic-1.0-Perl OR GPL-1.0-or-later')
depends=(
    'perl'
    'perl-socket>=2.007'
    'perl-test-simple'
    'perl-time-hires'
)
makedepends=('perl-extutils-makemaker')
checkdepends=(
    'perl-test-pod>=1.22'
    'perl-test-simple'
)
options=('!emptydirs')
source=("https://cpan.metacpan.org/authors/id/${_author::1}/${_author::2}/$_author/$_dist-$pkgver.tar.gz")
sha256sums=('71eac637a50a0f0be957694f043526de672083fc63e9c834bd095ef5969cfec6')

build()
{
    cd "$_dist-$pkgver"

    unset PERL_MM_OPT PERL5LIB PERL_LOCAL_LIB_ROOT
    export PERL_MM_USE_DEFAULT=1

    /usr/bin/perl Makefile.PL NO_PACKLIST=1 NO_PERLLOCAL=1
    make
}

check()
{
    cd "$_dist-$pkgver"

    unset PERL5LIB PERL_LOCAL_LIB_ROOT

    make test
}

package()
{
    cd "$_dist-$pkgver"

    unset PERL5LIB PERL_LOCAL_LIB_ROOT

    make install INSTALLDIRS=vendor DESTDIR="$pkgdir"
}
