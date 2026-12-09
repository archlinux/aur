# Maintainer: Rod Kay <charlie5 on #ada at irc.libera.chat>

pkgname=vss-extra
pkgdesc='Ada libraries for handling JSON, Regexp, XML and other features based on vss-text.'
pkgver=27.0w
pkgrel=3
#epoch=1

url=https://github.com/AdaCore/vss-extra

arch=(x86_64)
license=('Apache-2.0 WITH LLVM-exception')
options=(!lto)   # The static libraries would otherwise ship slim LTO objects, which makepkg strips.

depends=(vss-text xmlada)   # xmlada: for the vss_xml_xmlada library.
makedepends=(gprbuild)
         
source=(https://github.com/charlie5/archlinux-gnatstudio-support/raw/refs/heads/main/gnatstudio-sources-2026/vss-extra-src.tar.gz)
sha256sums=(d09625671f1b4d29e6f79ccf36dc1a314499290021c6ae38e5e6025bb3d96528)


build()
{
   cd $srcdir/vss-extra-27.0w-20260409-167B2-src
   
   # Pass makepkg's flags. The projects put ADAFLAGS before their own switches, so the release profile's -O3
   # still applies.
   #
   local _ada_flags="${CFLAGS//-Wformat}"
   _ada_flags="${_ada_flags//-Werror=format-security}"

   ADAFLAGS="$_ada_flags" make build-all-libs GPRFLAGS="-largs $LDFLAGS -gargs"
}


package()
{
   cd $srcdir/vss-extra-27.0w-20260409-167B2-src

   make install-all-libs PREFIX=$pkgdir/usr
   #make install PREFIX=$pkgdir/usr

   # Install the license.
   #
   install -D -m644     \
      LICENSE.txt       \
      $pkgdir/usr/share/licenses/$pkgname/LICENSE.txt
}