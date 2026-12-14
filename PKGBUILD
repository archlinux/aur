# Maintainer: Rod Kay <rodakay5 at gmail dot com>

pkgname=gnatdoc
pkgdesc='GNAT documentation generation tool.'
pkgver=27.0w
pkgrel=3

url=https://github.com/AdaCore/gnatdoc
arch=(x86_64)
license=(GPL-3.0-or-later 'GPL-3.0-or-later WITH GCC-exception-3.1' 'Apache-2.0 WITH LLVM-exception')

depends=(gnatcoll-core markdown libadalang)
makedepends=(gprbuild
             python-sphinx
             python-sphinx_rtd_theme
             texlive-binextra
             texlive-fontsrecommended
             texlive-latexextra)
checkdepends=(python-e3-testsuite)

options=(!strip !lto)   # !lto: the installed object files are linked by ada_language_server.

source=(https://github.com/charlie5/archlinux-gnatstudio-support/raw/refs/heads/main/gnatstudio-sources-2026/gnatdoc4-src.tar.gz)
sha256sums=(d9f0adc837e3d0392d7cff05a9b58482abd6ff46d59025580315fbb2bc5c74ab)

_srcdir="gnatdoc4-27.0w-20260409-1625F-src"


build()
{
    cd "$srcdir/$_srcdir"

    export LIBRARY_TYPE=relocatable

    # The project files set no optimisation level, so pass makepkg's flags (which include '-O2').
    #
    local _ada_flags="${CFLAGS//-Wformat}"
    _ada_flags="${_ada_flags//-Werror=format-security}"

    gprbuild -j0 -p -P gnat/libgnatdoc.gpr -cargs $_ada_flags -largs $LDFLAGS -gargs
    gprbuild -j0 -p -P gnat/gnatdoc.gpr    -cargs $_ada_flags -largs $LDFLAGS -gargs

    ## Build the documentation. Its output goes to log files, so show their ends if it fails.
    #
    make build-documentation   \
        1> make_docs-1.log     \
        2> make_docs-2.log     \
      || { tail -n 40 make_docs-1.log make_docs-2.log; false; }
}


check()
{
    cd "$srcdir/$_srcdir"

    # Build the test drivers against the relocatable libraries, with the same flags as build(), so that the library
    # isn't recompiled. Upstream's 'build-tests' would link them statically against every dependency.
    #
    export LIBRARY_TYPE=relocatable

    local _ada_flags="${CFLAGS//-Wformat}"
    _ada_flags="${_ada_flags//-Werror=format-security}"

    gprbuild -j0 -p -P gnat/tests/test_drivers.gpr -cargs $_ada_flags -largs $LDFLAGS -gargs

    # Run upstream's test suite. Its 'executable' tests run the gnatdoc just built, which finds its resources in
    # 'share/gnatdoc' next to 'bin'. The gpr_messages test expects GPR_PROJECT_PATH to list a directory, so give it
    # one that is already on the default search path.
    #
    cd testsuite
    GPR_PROJECT_PATH=/usr/share/gpr PATH="$srcdir/$_srcdir/bin:$PATH" python testsuite.py --show-error-output
}


package()
{
    cd "$srcdir/$_srcdir"

    ## Install the binary, and its HTML and ODF templates. Usage mode leaves out the program's sources and project
    #  file.
    #
    gprinstall gnat/gnatdoc.gpr                              \
               --prefix="$pkgdir/usr"                        \
               --mode=usage                                  \
               --create-missing-dirs                         \
               -XGPR_UNIT_PROVIDER_LIBRARY_TYPE=relocatable  \
               -XGPR2_LIBRARY_TYPE=relocatable

    ## Install the library.
    #
    gprinstall gnat/libgnatdoc.gpr  \
               --prefix="$pkgdir/usr" \
               --create-missing-dirs

    ## Install the documentation.
    #
    PREFIX="$pkgdir/usr"                            \
    make -o build-documentation install-documentation  \
         1> install-docs-1.log  \
         2> install-docs-2.log  \
      || { tail -n 40 install-docs-1.log install-docs-2.log; false; }

    ## Install the licenses.
    #
    install -D -m644 LICENSE                    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -D -m644 LICENSE.APACHE-2.0         "$pkgdir/usr/share/licenses/$pkgname/LICENSE.APACHE-2.0"
    install -D -m644 LICENSE.GCC-EXCEPTION-3.1  "$pkgdir/usr/share/licenses/$pkgname/LICENSE.GCC-EXCEPTION-3.1"
    install -D -m644 LICENSE.GPL-3.0-OR-LATER   "$pkgdir/usr/share/licenses/$pkgname/LICENSE.GPL-3.0-OR-LATER"
    install -D -m644 LICENSE.LLVM-EXCEPTION     "$pkgdir/usr/share/licenses/$pkgname/LICENSE.LLVM-EXCEPTION"
}
