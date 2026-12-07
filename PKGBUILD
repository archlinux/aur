# Maintainer: Rod Kay <rodakay5 at gmail dot com>

pkgname=ada-libfswatch
pkgdesc='An Ada binding to the libfswatch library in the fswatch project.'
pkgver=27.0w
pkgrel=3
epoch=1

url=https://github.com/AdaCore/ada_libfswatch
arch=(x86_64)
license=('GPL-3.0-or-later WITH GCC-exception-3.1')
options=(!lto)

depends=(fswatch gnatcoll-core)
makedepends=(gprbuild)

_repo_name=ada_libfswatch
_source_dir=ada_libfswatch-27.0w-20260409-1635C-src

source=(https://github.com/charlie5/archlinux-gnatstudio-support/raw/refs/heads/main/gnatstudio-sources-2026/ada_libfswatch-src.tar.gz
        0001-Use-system-libfswatch-install.patch
        0002-Build-dynamic-library.patch
        0003-Makefile-allow-passing-custom-flags-to-gprbuild.patch)

sha256sums=(5549ae0082edd7302d9e4662fcfd8846b0cfbe3e982b3ff1b5dd27e910731364
            a1947e1d8b0f0449d196d422d0a2fd038fd8aa6e0abdd533cf71dbece901492b
            904c986f2cb67744f8799ec7770f73f3f893713d0ccc5f4c552d8d9a3cc9dae8
            53dc07cbb68b3ddfdb3133b0c2edb9878818fcba54d2f1dbc70b8821cf42d1cf)


prepare()
{
   cd $srcdir/$_source_dir

   patch -p1 < $srcdir/0001-Use-system-libfswatch-install.patch
   patch -p1 < $srcdir/0002-Build-dynamic-library.patch
   patch -p1 < $srcdir/0003-Makefile-allow-passing-custom-flags-to-gprbuild.patch
}


build()
{
   cd $srcdir/$_source_dir

   ADA_FLAGS="$CFLAGS"
   ADA_FLAGS="${ADA_FLAGS//-Wformat}"
   ADA_FLAGS="${ADA_FLAGS//-Werror=format-security}"

   make GPRBUILD_FLAGS="-vh -R -cargs $ADA_FLAGS -largs $LDFLAGS -gargs"
}


package()
{
   cd $srcdir/$_source_dir

   # Install the Ada binding only. 'make install' runs 'gprinstall -r', which would also copy the system's libfswatch
   # library and headers into this package.
   #
   OS=unix \
   gprinstall -f -p -P ada_libfswatch --prefix="$pkgdir/usr"

   # Install the project file for the system libfswatch, which 'ada_libfswatch.gpr' imports.
   #
   install -D -m644 c_lib/c_libfswatch.gpr "$pkgdir/usr/share/gpr/c_libfswatch.gpr"
   
   # Install the license.
   #
   install -D -m644     \
      COPYING3          \
      $pkgdir/usr/share/licenses/ada-libfswatch/COPYING3

   # Install the custom license.
   #
   install -D -m644     \
      COPYING.RUNTIME   \
      $pkgdir/usr/share/licenses/ada-libfswatch/COPYING.RUNTIME
}