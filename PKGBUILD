# Maintainer: Rod Kay   <rodakay5 at gmail dot com>

pkgname=ada-web-server
epoch=1
pkgver=25.2.0
pkgrel=8
pkgdesc='A complete embeddable web application framework for Ada.'

arch=(x86_64)
url='https://github.com/AdaCore/aws'
license=(GPL-3.0-or-later 'GPL-3.0-or-later WITH GCC-exception-3.1')   # The demos, tests and tools lack the exception.
options=(!lto)

depends=(gcc-ada
         gnatcoll-core
         openssl
         python
         zlib)

makedepends=(gprbuild
             texlive-meta
             python-sphinx
             python-sphinx_rtd_theme)

provides=(aws)


_templates_parser_ver=25.0.0

source=(aws.tar.gz::https://github.com/AdaCore/aws/archive/refs/tags/v$pkgver.tar.gz
        templates-parser.tar.gz::https://github.com/AdaCore/templates-parser/archive/refs/tags/v$_templates_parser_ver.tar.gz
        set_debug_to_false_in_makefile_conf.patch
        openssl-4.patch)

sha256sums=(0d78b31f396952ee134babb83c4be6ae0b1ae795c430f0655bd0cda466cfd7f3
            03cd620c658aee3c2d69be0a8369e45666dc51d25d3cb580b77c4ad471446041
            1dbf3251e9c3e40c9e958bf44669fb46248e5f18fe774eda1beec243fe01e17d
            6a78b890ad32b7153ff50634315480d52385136beedd1ed0c4e428bac547f95c)


prepare()
{
   cd $srcdir/aws-$pkgver

   rmdir templates_parser
   ln -s $srcdir/templates-parser-$_templates_parser_ver templates_parser

   patch -Np0 -i $srcdir/set_debug_to_false_in_makefile_conf.patch

   # Port the OpenSSL binding to OpenSSL 4, which removed the version-specific TLSv1*_method functions and
   # ERR_remove_state. The TLSv1, TLSv1_1 and TLSv1_2 modes use the general TLS method, limited to their version.
   # It still works with OpenSSL 3.
   #
   patch -Np1 -i $srcdir/openssl-4.patch

   # Fix a typo for the '|CLOSE_ON_EXEC|' substitution, which showed as raw text in the user's guide.
   #
   sed -i 's/|CLOSE_ONE_EXEC|/|CLOSE_ON_EXEC|/' docs/source/using_aws.rst
}


build()
{
   # Pass makepkg's flags. shared.gpr puts ADAFLAGS after the release mode's -O2, and already gives C code CFLAGS and
   # the tools LDFLAGS.
   #
   local _ada_flags="${CFLAGS//-Wformat}"
   _ada_flags="${_ada_flags//-Werror=format-security}"
   export ADAFLAGS="$_ada_flags"

   cd $srcdir/aws-$pkgver/templates_parser

   PRJ_BUILD=Release DEBUG=false make prefix=/usr setup
   PRJ_BUILD=Release DEBUG=false make build


   cd $srcdir/aws-$pkgver

   PRJ_BUILD=Release DEBUG=false make -j1 prefix=/usr SOCKET=openssl setup
   # aws.gpr is an aggregate library, which ignores its projects' linker options, so pass LDFLAGS for libaws.so.
   #
   PRJ_BUILD=Release DEBUG=false make -j1 build GPRBUILD="gprbuild -largs $LDFLAGS -gargs"

   cd $srcdir/aws-$pkgver/docs

   # The docs' output goes to log files, so show their ends if the build fails.
   #
   make -j1 html latexpdf          \
        1> build_docs-warnings.log \
        2> build_docs-errors.log   \
     || { tail -n 40 build_docs-warnings.log build_docs-errors.log; false; }
}


package()
{
   cd $srcdir/aws-$pkgver

   make -j1 DESTDIR=$pkgdir install

   rm $pkgdir/usr/bin/{templates2ada,templatespp}

   # Remove the build directory from the installed project's linker options. The libraries are found in /usr/lib.
   #
   sed -i "s|\"-L$srcdir/[^\"]*\", ||g" "$pkgdir/usr/share/gpr/aws.gpr"

   # Don't install the GNAT Studio plug-ins. GNAT Studio no longer reads share/gps, aws.py is Python 2 code that
   # Python 3 can't compile, and the ada2wsdl and wsdl2aws tools they run aren't built.
   #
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
