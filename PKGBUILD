# Maintainer: Rod Kay <rodakay5 at gmail dot com>

pkgname=polyorb
pkgdesc='Provides the Distributed Systems Annex (DSA) to build distributed applications with Ada.'

epoch=1
pkgver=26.2
pkgrel=7

arch=(x86_64)
url='https://github.com/AdaCore/PolyORB'
license=('GPL-3.0-or-later WITH GCC-exception-3.1')
options=(!lto)

depends=(gcc-ada
         xmlada
         gnatcoll-core)

makedepends=(git
             gprbuild
             autoconf
             automake
             python-sphinx
             python-sphinx_rtd_theme
             python-sphinxcontrib-bibtex
             texlive-meta)

#source=(git+https://github.com/AdaCore/PolyORB.git#branch=$pkgver
source=(git+https://github.com/charlie5/PolyORB.git#commit=2339728e167cf611589883afd834d8e63a136a0e
#        patch-Makefile.in
        json-build.sh-update_to_gnat22-patch
        Makefile.in-update_to_gnat22-patch
        polyorb_common.gpr-update_to_gnat22-patch)

sha256sums=(SKIP
#            c0703efe44949b5adb1be9fcb44110a132fbca81dda690a6623bc326df94328a
            705eb90b1ca895b1cae5a8e589c1da367e7bd6e0178d4c284908fe6291f630d8
            f80fa5fd04a56c4d20c5768fc8cbdcc3b57734c32d059db00c999b51265db338
            9653e61e564eb00de9dcc372fd68f6bc14822ea28056556ced9cc3e0c2a08787)


prepare()
{
   cd $srcdir/PolyORB

 #  patch -p1 -i $srcdir/patch-Makefile.in
   patch -p0 -i $srcdir/json-build.sh-update_to_gnat22-patch
   patch -p0 -i $srcdir/Makefile.in-update_to_gnat22-patch
   patch -p0 -i $srcdir/polyorb_common.gpr-update_to_gnat22-patch

   # Enable the gnatcoll support, which configure silently disabled: it tested HAVE_GNAT_PROJECT_gnatcoll, but the
   # project check sets HAVE_GNAT_PROJECT_gnatcoll_core.
   #
   sed -i 's/HAVE_GNAT_PROJECT_gnatcoll"/HAVE_GNAT_PROJECT_gnatcoll_core"/' configure.ac support/ada.m4

   support/reconfig

   # 'support/reconfig' does not generate the 'compile' and 'missing' files, so create them.
   #
   touch support/compile support/missing

   # Enable the docs' bibliography, which upstream disabled while the Sphinx plug-in wasn't installed, so citations
   # showed as raw ':cite:' text. Also fix the path of a file that the RT-CORBA chapter includes.
   #
   sed -i "s/^extensions = \['sphinx_rtd_theme'\]$/extensions = ['sphinxcontrib.bibtex', 'sphinx_rtd_theme']\nbibtex_bibfiles = ['polyorb_ug.bib']/" \
       doc/conf.py
   sed -i 's|^\.\. literalinclude:: polyorb-rtcorba_p-setup\.ads$|.. literalinclude:: ../src/corba/rtcorba/polyorb-rtcorba_p-setup.ads|' \
       doc/RT-CORBA.rst
}


build()
{
   cd $srcdir/PolyORB

   CFLAGS="${CFLAGS//-Wformat}"
   CFLAGS="${CFLAGS//-Werror=format-security}"

   # configure passes CFLAGS to the Ada and C compilers. Pass LDFLAGS to the programs' links, through the user hook
   # for extra gprbuild and gnatmake switches.
   #
   EXTRA_GNATMAKE_FLAGS="-largs $LDFLAGS" \
   ./configure --prefix=/usr                                             \
               --enable-warnings=n                                       \
               --with-gprbuild=yes                                       \
               --with-gnatcoll=yes                                       \
               --with-appli-perso="corba dsa moma"                       \
               --with-proto-perso="giop soap"                            \
               --with-corba-services="event ir naming notification time" \
               --without-openssl     # PolyORB's SSL code needs porting to OpenSSL 4 (TLSv1*_method are gone).
#              --enable-debug=yes \
#              --enable-assertion-policy=Check

   make -j1

   # The docs' output goes to log files, so show their ends if the build fails.
   #
   make -j1 docs                   \
        1> build_docs-warnings.log \
        2> build_docs-errors.log   \
     || { tail -n 40 build_docs-warnings.log build_docs-errors.log; false; }
}


package()
{
   cd $srcdir/PolyORB

   make -j1 DESTDIR=$pkgdir install

   # The sources generated from IDL files name their IDL source, with the build directory, in their header comments.
   # GNAT's source checksums ignore comments, so this doesn't affect the installed .ali files.
   #
   find "$pkgdir/usr/include/polyorb" -name '*.ad[sb]' -exec sed -i "s|$srcdir/||g" {} +

   # Move the GNAT Studio help menu plug-in from share/gps, which GNAT Studio no longer reads, to where it looks, and
   # point it at the user's guide's actual file.
   #
   install -Dm644 -t "$pkgdir/usr/share/gnatstudio/plug-ins" "$pkgdir/usr/share/gps/plug-ins/polyorb_gps.xml"
   sed -i 's|<name>html/polyorb_ug/index.html</name>|<name>html/ug_contents.html</name>|' \
       "$pkgdir/usr/share/gnatstudio/plug-ins/polyorb_gps.xml"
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
