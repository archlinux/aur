# Maintainer: Rod Kay <rodakay5 at gmail dot com>

pkgname=gnatformat
pkgdesc='An opinionated code formatter for the Ada language.'
pkgver=27.0w
pkgrel=4
epoch=1

url='https://github.com/AdaCore/gnatformat'

arch=(x86_64)
license=('Apache-2.0 WITH LLVM-exception')

options=(!lto)   # The static libraries would otherwise ship slim LTO objects, which makepkg strips.
depends=(gcc-ada libadalang vss-extra)   # 'vss-extra' provides 'vss_os'.
makedepends=(gprbuild)
checkdepends=(python-e3-testsuite)

source=(https://github.com/charlie5/archlinux-gnatstudio-support/raw/refs/heads/main/gnatstudio-sources-2026/gnatformat-src.tar.gz)
sha256sums=(2a8d1e2684563cc958ef2b0817a2876383bf00699c0ffe3baaf992f0cbad3a98)


build()
{
   cd $srcdir/gnatformat-27.0w-20260409-162F3-src

   # Pass makepkg's flags. Strip -O2: the flags come after the prod mode's -Ofast. 'bin' re-checks the library
   # project, so both steps need the same flags.
   #
   local _ada_flags="${CFLAGS//-Wformat}"
   _ada_flags="${_ada_flags//-Werror=format-security}"
   _ada_flags="${_ada_flags//-O2}"
   local _build_flags="\$(BASE_BUILD_FLAGS) -cargs $_ada_flags -largs $LDFLAGS -gargs"

   LIBRARY_TYPE=relocatable make BUILD_MODE=prod COMMON_BUILD_FLAGS="$_build_flags" lib
   LIBRARY_TYPE=relocatable make BUILD_MODE=prod COMMON_BUILD_FLAGS="$_build_flags" bin
}


check()
{
   cd $srcdir/gnatformat-27.0w-20260409-162F3-src

   # Run upstream's test suite on the gnatformat just built, which is in 'bin'.
   #
   PATH="$PWD/bin:$PATH" python testsuite/testsuite.py --show-error-output
}


package()
{
   cd $srcdir/gnatformat-27.0w-20260409-162F3-src

   # Use 'install-bin', since 'install-bin-stripped' strips the binary in prod mode, which defeats makepkg's debug
   # package.
   #
   make BUILD_MODE=prod PREFIX=$pkgdir/usr install-lib
   make BUILD_MODE=prod PREFIX=$pkgdir/usr install-bin


   ## Install the license.
   #
   install -D -m644 \
      LICENSE.txt   \
      $pkgdir/usr/share/licenses/$pkgname/LICENSE.txt
}
