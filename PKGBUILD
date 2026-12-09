# Maintainer: Rod Kay <rodakay5 at gmail dot com>

pkgbase=gpr
pkgdesc='Parser for Ada GPR project files.'
pkgname=(gpr gpr2tools)
pkgver=27.0w
pkgrel=5

_srcname=gpr2-27.0w-20260324-164D3-src

url='https://github.com/AdaCore/gpr'
arch=(x86_64)
options=(!lto)     # makepkg would strip the LTO objects out of the installed static libraries.
license=(GPL-3.0-or-later 'Apache-2.0 WITH LLVM-exception')


depends=(gnatcoll-core
         gnatcoll-gmp
         gnatcoll-iconv
         xmlada)

makedepends=(gprbuild
             python-sphinx
             python-sphinx_rtd_theme
             texlive-binextra
             texlive-fontsrecommended
             texlive-latexextra)


source=("https://github.com/charlie5/archlinux-gnatstudio-support/raw/refs/heads/main/gnatstudio-sources-2026/gpr2-src.tar.gz")
sha256sums=('24558c997acd35e755dbc58d8e6ad8ce2ba680e7b5a90c63e6d03f1311b8a38d')


prepare()
{
    cd "$srcdir/$_srcname"

    sed -i 's/libexec/lib/g' tools/projects/gpr2tools.gpr

    # Fix a typo for the ':samp:' role, which shows as raw text in the GPRbuild user's guide. Fixed upstream since.
    #
    sed -i 's/:smap:/:samp:/g' doc/gprbuild_ug/companion_tools.rst
}


build()
{
    cd "$srcdir/$_srcname"


    # Strip GCC warning flags that GNAT does not understand, and -O2: the flags come after the project's switches,
    # which use -Ofast for much of the library.
    #
    local _ada_flags="${CFLAGS//-Wformat}"
    _ada_flags="${_ada_flags//-Werror=format-security}"
    _ada_flags="${_ada_flags//-O2}"

    # The install prefix is given to each install target, so that each package installs into its own '$pkgdir'.
    #
    make setup prefix=/usr GPR2KBDIR=/usr/share/gprconfig ENABLE_SHARED=yes \
               GPRBUILD_OPTIONS="-cargs $_ada_flags -largs $LDFLAGS -gargs"
    make -j1     # Building w/o -j1 can cause gcc to crash.


    ## Generate documentation. Its output goes to log files, so show their ends if it fails.
    #
    make -C doc \
         html pdf \
         1>build-docs-warnings.log \
         2>build-docs-errors.log \
      || { tail -n 40 build-docs-warnings.log build-docs-errors.log; false; }

    make -C doc/gpr2_user_manual \
         all \
         1>build-user_manual-warnings.log \
         2>build-user_manual-errors.log \
      || { tail -n 40 build-user_manual-warnings.log build-user_manual-errors.log; false; }
}


package_gpr()
{
    pkgdesc='Ada GPR project file parser library.'
    license=('Apache-2.0 WITH LLVM-exception')
    depends=(gcc-ada gnatcoll-core gnatcoll-gmp gnatcoll-iconv xmlada)

    cd "$srcdir/$_srcname"


    make -j1 prefix="$pkgdir/usr" install-libs

    cp "$pkgdir/usr/include/gpr2.static/"* \
       "$pkgdir/usr/include/gpr2.relocatable/"


    ## Install the documentation.
    #
    install -d "$pkgdir/usr/share/doc/$pkgname"

    cp -r doc/gpr2_user_manual/build/html \
          "$pkgdir/usr/share/doc/$pkgname/"
    cp    doc/gpr2_user_manual/build/latex/gpr2libraryusermanual.pdf \
          "$pkgdir/usr/share/doc/$pkgname/"


    ## Install the license.
    #
    install -Dm644 LICENSE-lib \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE-lib"
}


package_gpr2tools()
{
    pkgdesc='Ada GPR project file parser tools.'
    license=(GPL-3.0-or-later)
    depends=(gpr)

    cd "$srcdir/$_srcname"


    make -j1 prefix="$pkgdir/usr" install-tools

    mv "$pkgdir/usr/share/examples/gprbuild" \
       "$pkgdir/usr/share/examples/gprbuild2"                 # Conflicts with 'gprbuild' package.
    
    mv "$pkgdir/usr/bin/gprconfig" \
       "$pkgdir/usr/bin/gprconfig2"                           # Conflicts with 'gprbuild' package.

    mv "$pkgdir/usr/bin/gprbuild" \
       "$pkgdir/usr/bin/gprbuild2"                            # Conflicts with 'gprbuild' package.

    mv "$pkgdir/usr/bin/gprclean" \
       "$pkgdir/usr/bin/gprclean2"                            # Conflicts with 'gprbuild' package.

    mv "$pkgdir/usr/bin/gprinstall" \
       "$pkgdir/usr/bin/gprinstall2"                          # Conflicts with 'gprbuild' package.


    ## Install the documentation.
    #
    install -d "$pkgdir/usr/share/doc/$pkgname"

    cp -r doc/html \
          "$pkgdir/usr/share/doc/$pkgname/"
    cp    doc/pdf/gprbuild_ug.pdf \
          "$pkgdir/usr/share/doc/$pkgname/"


    ## Install the license.
    #
    install -Dm644 LICENSE-tool \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE-tool"
}
