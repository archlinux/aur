# Maintainer: ryoskzypu <ryoskzypu@proton.me>

_author=NUFFIN
_dist=Devel-STDERR-Indent
pkgname=perl-${_dist@L}
pkgver=0.06
pkgrel=1
pkgdesc='Indents STDERR to aid in print-debugging recursive algorithms.'
arch=('any')
url=https://metacpan.org/dist/$_dist
license=('LicenseRef-unknown')
depends=(
    'perl'
    'perl-moose'
    'perl-namespace-clean'
    'perl-sub-exporter'
    'perl-task-weaken'
)
makedepends=('perl-extutils-makemaker')
options=('!emptydirs')
source=(
    "https://cpan.metacpan.org/authors/id/${_author::1}/${_author::2}/$_author/$_dist-$pkgver.tar.gz"
    'license-unknown.txt'
)
sha256sums=(
    '9e944836f75a6741c414da15957234025c056005cd67f86d117c99ce66b43303'
    'dc907f17f3002c23be9ce945587f35d97d24b1e48587e3d673bd8250452865fb'
)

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
    install -Dm644 ../license-unknown.txt -t "$pkgdir/usr/share/licenses/$pkgname/"
}
