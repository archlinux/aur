# Maintainer: Rod Kay <rodakay5 at gmail dot com>

pkgname=lal-refactor
pkgdesc='A collection of source code refactoring tools for Ada.'
pkgver=27.0w
pkgrel=4
epoch=1

url='https://github.com/AdaCore/lal-refactor'

arch=(x86_64)
license=('Apache-2.0 WITH LLVM-exception')

options=(!lto)   # The static libraries would otherwise ship slim LTO objects, which makepkg strips.
depends=(gcc-ada adasat libadalang-tools vss-extra)   # 'vss-extra' provides 'vss_json' and 'vss_os'.
makedepends=(gprbuild)

source=(https://github.com/charlie5/archlinux-gnatstudio-support/raw/refs/heads/main/gnatstudio-sources-2026/lal-refactor-src.tar.gz)
sha256sums=(d996b39a0a5898c88e1b4ac8d40d5778341aeda609eb21929a603f36bec112fd)


build()
{
   cd $srcdir/lal-refactor-27.0w-20260409-16484-src

   # Pass makepkg's flags. The Makefile has no variable for them, but '-j$(PROCESSORS)' ends each gprbuild command.
   # Strip -O2: the flags come after the prod mode's -Ofast. 'bin' re-checks the library project, so both steps need
   # the same flags.
   #
   local _ada_flags="${CFLAGS//-Wformat}"
   _ada_flags="${_ada_flags//-Werror=format-security}"
   _ada_flags="${_ada_flags//-O2}"
   local _processors="0 -cargs $_ada_flags -largs $LDFLAGS -gargs"

   LIBRARY_TYPE=relocatable make BUILD_MODE=prod PROCESSORS="$_processors" lib
   LIBRARY_TYPE=relocatable make BUILD_MODE=prod PROCESSORS="$_processors" bin
}


package()
{
   cd $srcdir/lal-refactor-27.0w-20260409-16484-src

   make BUILD_MODE=prod PREFIX=$pkgdir/usr install

   ## Install the license.
   #
   install -D -m644 \
      LICENSE.txt   \
      $pkgdir/usr/share/licenses/$pkgname/LICENSE.txt
}
