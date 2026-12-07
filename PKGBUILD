# Maintainer: Rod Kay <rodakay5 at gmail dot com>

pkgname=gnatcoll-sqlite
pkgdesc='GNAT Components Collection - SQLite database support.'
pkgver=27.0w
pkgrel=3
epoch=1

_repo_name=gnatcoll-db
_source_dir=gnatcoll-db-27.0w-20260324-165F4-src

url=https://github.com/AdaCore/gnatcoll-db
arch=(i686 x86_64)
license=('GPL-3.0-or-later WITH GCC-exception-3.1')
options=(!lto)

depends=(gnatcoll-sql sqlite)
makedepends=(gprbuild
             python-sphinx
             python-sphinx_rtd_theme
             texlive-binextra
             texlive-fontsrecommended
             texlive-latexextra)

source=(https://github.com/charlie5/archlinux-gnatstudio-support/raw/refs/heads/main/gnatstudio-sources-2026/gnatcoll-db-src.tar.gz)
sha256sums=(e78dae022a70f60ecbbee0e1a79b999d706fe078efa149b1664777293b1dfef8)


build()
{
    cd $srcdir/$_source_dir/sqlite

    # Rid flags not used by Ada.
    #
    CFLAGS="${CFLAGS//-Wformat}"
    CFLAGS="${CFLAGS//-Werror=format-security}"

    # Link the system SQLite, rather than the outdated copy embedded in the sources.
    #
    make setup BUILD=PROD prefix=/usr GNATCOLL_SQLITE=external
    make -j1 GPRBUILD_OPTIONS="-R -cargs $CFLAGS -largs $LDFLAGS -gargs"
  

    # Build documentation.
    #
    cd $srcdir/$_source_dir
    
    make -C docs html latexpdf      \
         1> build-docs-warnings.log \
         2> build-docs-errors.log 
}


package()
{
    cd $srcdir/$_source_dir/sqlite

    # Make one install at a time to avoid GPRinstall reading/writing to
    # the same installed project files at the same time.
    #
    make prefix="$pkgdir/usr" install -j1


    # Install the documentation.
    #
    mkdir -p $pkgdir/usr/share/doc/$pkgname
    
    cp -r ../docs/_build/html                  $pkgdir/usr/share/doc/$pkgname
    cp    ../docs/_build/latex/gnatcoll-db.pdf $pkgdir/usr/share/doc/$pkgname
    
    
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