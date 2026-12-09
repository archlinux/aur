# Maintainer: Rod Kay <rodakay5 at gmail dot com>

pkgname=xdiff-ada
pkgdesc='An Ada binding to the xdiff library.'
pkgver=27.0w
pkgrel=2

url='https://github.com/AdaCore/xdiff'

arch=(x86_64)
license=(GPL-3.0-only)

depends=(gcc-ada)
makedepends=(gprbuild)
options=(!lto)   # The static libraries would otherwise ship slim LTO objects, which makepkg strips.

source=(https://github.com/charlie5/archlinux-gnatstudio-support/raw/refs/heads/main/gnatstudio-sources-2026/xdiff-src.tar.gz)
sha256sums=(8adb2af5c390bf1894b0cd1cf7dad1275d665bbda23d06804043ca67bba98a54)


build()
{
   cd $srcdir/xdiff-27.0w-20260409-16729-src

   # Run the Makefile's build command with makepkg's flags. ADAFLAGS comes before the project's -O3, so it needs no
   # change. The C flags come after the project's -O3, so drop their -O2. Nothing is linked, so LDFLAGS isn't needed.
   #
   local _ada_flags="${CFLAGS//-Wformat}"
   _ada_flags="${_ada_flags//-Werror=format-security}"

   ADAFLAGS="$_ada_flags" gprbuild -p -P xdiff.gpr -cargs:C ${CFLAGS//-O2} -gargs
}


check()
{
   cd $srcdir/xdiff-27.0w-20260409-16729-src

   # Build upstream's two test programs with the same flags as build(), so that the library isn't recompiled.
   #
   local _ada_flags="${CFLAGS//-Wformat}"
   _ada_flags="${_ada_flags//-Werror=format-security}"

   ADAFLAGS="$_ada_flags" gprbuild -p -P testsuite/test.gpr -cargs:C ${CFLAGS//-O2} -gargs

   # The programs print their results without checking them. test1 diffs two small Ada files, and its edits must be
   # the lines that GNU diff reports. test2 diffs two long files and must find 464 edits.
   #
   cd testsuite
   ./obj/test1 > test1.out
   ./obj/test2 > test2.out

   diff -u <(diff resources/basic1.adb resources/basic2.adb | sed -n 's/^< /- /p; s/^> /+ /p') \
           <(grep -E '^[-+] ' test1.out)
   grep -qx 'The number of textEdit is: 464' test2.out || { cat test2.out; false; }
}


package()
{
   cd $srcdir/xdiff-27.0w-20260409-16729-src

   make DESTDIR=$pkgdir/usr install


   ## Install the license.
   #
   install -D -m644 \
      LICENSE       \
      $pkgdir/usr/share/licenses/$pkgname/LICENSE
}
