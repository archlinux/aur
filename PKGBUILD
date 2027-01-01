# Maintainer: ryoskzypu <ryoskzypu@proton.me>
# Contributor: Laël Guillemenot <zeppelinlg@gmail.com>

_author=RJBS
_dist=Cache-Cache
pkgname=perl-${_dist@L}
pkgver=2.00
pkgrel=1
pkgdesc='implements the Cache interface.'
arch=('any')
url=https://metacpan.org/dist/$_dist
license=('Artistic-1.0-Perl OR GPL-1.0-or-later')
depends=(
    'perl'
    'perl-digest-sha1>=2.02'
    'perl-error>=0.15'
    'perl-ipc-sharelite>=0.09'
    'perl-pathtools>=0.82'
    'perl-storable>=1.014'
)
makedepends=('perl-extutils-makemaker')
options=('!emptydirs')
source=("https://cpan.metacpan.org/authors/id/${_author::1}/${_author::2}/$_author/$_dist-$pkgver.tar.gz")
sha256sums=('e72c80d2194ca0f4da401f5b5f6f2e5de3dd8738c422bdb6e1c3c142a2b8ee07')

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
    install -Dm644 COPYING -t "$pkgdir/usr/share/licenses/$pkgname/"
}
