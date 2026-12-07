# Maintainer:  rodakay5 @ gmail dot com

pkgname=vulkada
pkgver=2026.09.07
pkgrel=1
pkgdesc="A complete Vulkan 1.4 thick binding for the Ada 2012 programming language."

arch=(i686 x86_64)
url=https://phasercat.com/vulkada
license=(LGPL-3.0-or-later)

makedepends=(gprbuild)

source=(https://phasercat.com/wp-content/uploads/2020/08/vulkada_090726.zip
        vulkada.gpr
        debug.pra)

sha256sums=('f3de1c162a954c23491df6b63ef37b2fad22f22877bf76569db18dae9d4fa524'
            '6a1d3c00ea491f354ac76d91a23738406e15c1e4d68520f358b4b7f3c0abfa28'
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

   gprbuild -P vulkada
}


package()
{
   cd $srcdir/vulkada

   gprinstall -p -P vulkada.gpr --prefix="$pkgdir/usr"

   # Install the license.
   install -D -m644 \
      "License.txt"     \
      "$pkgdir/usr/share/licenses/$pkgname/License.txt"
}
