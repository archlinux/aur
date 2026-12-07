# Maintainer:  Rod Kay <rodakay5 at gmail dot com>

pkgname=spark2014-bin
pkgver=16.2.0
pkgrel=2
pkgdesc='Formally defined programming language based on Ada (Binary version)'

url=https://github.com/alire-project/GNAT-FSF-builds
arch=(x86_64)
license=(GPL-3.0-or-later)

depends=(gmp zlib)
optdepends=('java-runtime: for the Z3 and cvc5 Java bindings'
            'python: for the Z3 Python bindings'
            'perl: for gprofng-display-html')
provides=(spark2014)
conflicts=(spark2014)

source=(https://github.com/alire-project/GNAT-FSF-builds/releases/download/gnatprove-$pkgver-1/gnatprove-x86_64-linux-$pkgver-1.tar.gz)
sha256sums=('dd9f64eb8c42cbac6344564e9197c2d4b4a7180db5aecbe7313c8a68f2099597')

package()
{
   cd gnatprove-x86_64-linux-$pkgver-1

   mkdir -p       $pkgdir/usr
   cp    -r  ./*  $pkgdir/usr
}
