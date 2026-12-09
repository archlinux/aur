# Maintainer: Rod Kay <rodakay5 at gmail dot com>


pkgname=gnatcoll-postgres
pkgdesc='GNAT Components Collection - Postgres database support.'
pkgver=27.0w
pkgrel=5
epoch=1

_repo_name=gnatcoll-db
_source_dir=gnatcoll-db-27.0w-20260324-165F4-src

url=https://github.com/AdaCore/gnatcoll-db
arch=(x86_64)
license=('GPL-3.0-or-later WITH GCC-exception-3.1')
options=(!lto)

depends=(gnatcoll-sql postgresql-libs)
makedepends=(gprbuild)

source=(https://github.com/charlie5/archlinux-gnatstudio-support/raw/refs/heads/main/gnatstudio-sources-2026/gnatcoll-db-src.tar.gz)
sha256sums=(e78dae022a70f60ecbbee0e1a79b999d706fe078efa149b1664777293b1dfef8)


build()
{
    cd $srcdir/$_source_dir/postgres

    # Pass makepkg's flags: CFLAGS as they are for the C code (postgres_support.c), and without the C-only format
    # warnings for Ada.
    #
    local _ada_flags="${CFLAGS//-Wformat}"
    _ada_flags="${_ada_flags//-Werror=format-security}"

    make setup BUILD=PROD prefix=/usr
    make -j1 GPRBUILD_OPTIONS="-R -cargs:Ada $_ada_flags -cargs:C $CFLAGS -largs $LDFLAGS -gargs"
}


package()
{
    cd $srcdir/$_source_dir/postgres

    # Make one install at a time to avoid GPRinstall reading/writing to
    # the same installed project files at the same time.
    #
    make prefix="$pkgdir/usr" install -j1


    # The gnatcoll-db documentation is installed by gnatcoll-sql.


    # Install the license.
    #
    install -D -m644      \
       ../COPYING3        \
       $pkgdir/usr/share/licenses/$pkgname/COPYING3

    # Install the custom license.
    #
    install -D -m644      \
       ../COPYING.RUNTIME \
       $pkgdir/usr/share/licenses/$pkgname/COPYING.RUNTIME
}