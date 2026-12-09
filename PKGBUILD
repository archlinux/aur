# Maintainer: Rod Kay   <charlie5 on #ada at irc.libera.chat>

pkgname=aunit
epoch=1
pkgver=25.0.0
pkgrel=4
pkgdesc='Ada unit testing framework.'

arch=(x86_64)
url='https://github.com/AdaCore/aunit'
license=('GPL-3.0-or-later WITH GCC-exception-3.1')

depends=(gcc-ada)
makedepends=(gprbuild
             python-sphinx
             python-sphinx_rtd_theme
             texlive-binextra
             texlive-fontsrecommended
             texlive-latexextra)
options=(!lto)   # The static library would otherwise ship slim LTO objects, which makepkg strips.

source=(https://github.com/AdaCore/aunit/archive/refs/tags/v$pkgver.tar.gz
        aunit.gpr.patch)
sha256sums=(6468914556c95504e9aed1dd81a1fc9969e56416bd3bb25dd3bae3905f35d379
            81b5f79ae62d43fbb1867059ed448dd88b1475d32ab902a0cabd77a11c330b9e)

_pkg_src_dir=$pkgname-$pkgver


prepare()
{
   cd $srcdir/$_pkg_src_dir

   patch -Np0 -i $srcdir/aunit.gpr.patch
}


build()
{
   cd $srcdir/$_pkg_src_dir

   # Pass makepkg's flags. They come after the project's -O2. Nothing is linked, so LDFLAGS isn't needed.
   #
   local _ada_flags="${CFLAGS//-Wformat}"
   _ada_flags="${_ada_flags//-Werror=format-security}"

   make GPROPTS_EXTRA="-cargs $_ada_flags -gargs"

   # The docs' output goes to log files, so show their ends if the build fails.
   #
   make -C doc all                 \
        1> build_docs-warnings.log \
        2> build_docs-errors.log   \
     || { tail -n 40 build_docs-warnings.log build_docs-errors.log; false; }
}


check()
{
   cd $srcdir/$_pkg_src_dir

   # Run AUnit's self-test, which fails if its results differ from 'test/expected.out'.
   # Pass the same flags as build(), so that the library isn't recompiled.
   #
   local _ada_flags="${CFLAGS//-Wformat}"
   _ada_flags="${_ada_flags//-Werror=format-security}"

   make -C test test PROJECT_PATH_ARG="GPR_PROJECT_PATH=$PWD/lib/gnat" LARGS="-cargs $_ada_flags -gargs"
}

package()
{
   cd $srcdir/$_pkg_src_dir

   make INSTALL=$pkgdir/usr install

   # Keep only the PDF from the LaTeX build directory, which 'make install' copies whole. Its other files (.aux, .fls,
   # .log, ...) are build leftovers, and some record the build directory.
   #
   find "$pkgdir/usr/share/doc/aunit/pdf" -mindepth 1 ! -name '*.pdf' -delete

   # Move the GNAT Studio help menu plug-in from share/gps, which GNAT Studio no longer reads, to where it looks, and
   # point it at the cookbook's actual file.
   #
   install -Dm644 -t "$pkgdir/usr/share/gnatstudio/plug-ins" "$pkgdir/usr/share/gps/plug-ins/aunit.xml"
   sed -i 's|<name>aunit.html</name>|<name>html/aunit_cb.html</name>|' \
       "$pkgdir/usr/share/gnatstudio/plug-ins/aunit.xml"
   rm -r "$pkgdir/usr/share/gps"

   # Install the license.
   #
   install -D -m644 \
      COPYING3      \
      $pkgdir/usr/share/licenses/$pkgname/COPYING3

   # Install the custom license.
   #
   install -D -m644   \
      COPYING.RUNTIME \
      $pkgdir/usr/share/licenses/$pkgname/COPYING.RUNTIME
}
