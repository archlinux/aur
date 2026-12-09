# Maintainer:  rodakay5 @ gmail dot com

pkgname=vulkada
pkgver=2026.09.07
pkgrel=3
pkgdesc="A complete Vulkan 1.4 thick binding for the Ada 2012 programming language."

arch=(x86_64)
url=https://phasercat.com/vulkada
license=(LGPL-3.0-or-later)

depends=(gcc-ada vulkan-icd-loader)
makedepends=(gprbuild)
options=(!lto)   # The static library would otherwise ship slim LTO objects, which makepkg strips.

source=(https://phasercat.com/wp-content/uploads/2020/08/vulkada_090726.zip
        vulkada.gpr
        debug.pra)

sha256sums=('f3de1c162a954c23491df6b63ef37b2fad22f22877bf76569db18dae9d4fa524'
            '939863b1c5574df8821e6285c2db995e08ecd7ac959578e6bf20937fd89298c1'
            '4514c213830bce24e2290046238e768daa54c7552d824afd832e018f5bcdffd9')

prepare()
{
   cd $srcdir/vulkada
   
   cp ../vulkada.gpr .
   cp ../debug.pra   .
}


build()
{
   cd $srcdir/vulkada

   # The 'fast' build mode is the optimised one ('debug' is the project's default).
   # Pass makepkg's flags, without -O2: they come after the mode's -O3. Nothing is linked, so LDFLAGS isn't needed.
   #
   local _ada_flags="${CFLAGS//-Wformat}"
   _ada_flags="${_ada_flags//-Werror=format-security}"
   _ada_flags="${_ada_flags//-O2}"

   gprbuild -p -P vulkada.gpr -XBuild_Mode=fast -cargs $_ada_flags -gargs
}


package()
{
   cd $srcdir/vulkada

   gprinstall -p -P vulkada.gpr -XBuild_Mode=fast --prefix="$pkgdir/usr"

   # Install the license.
   install -D -m644 \
      "License.txt"     \
      "$pkgdir/usr/share/licenses/$pkgname/License.txt"
}
