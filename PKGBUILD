# Maintainer: Christos Longros <chris.longros@gmail.com>

_pkgname=secretbase
_pkgver=1.4.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Cryptographic Hash Functions and Data Encoding"
arch=(x86_64)
url="https://cran.r-project.org/package=$_pkgname"
license=('MIT')
depends=(
  r
)
optdepends=(
  r-testthat
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('e7ee045af6950e4cc6edc76ef9428d4d')
b2sums=('e7070165645d8876f4713145d0445c5527e26dd8fb1bd2148ec851ecbbf14e07072712431be205b6efd8ba6b2d1ddab6c6864abd11207b96005d8bd2d45e7666')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"

  install -d "$pkgdir/usr/share/licenses/$pkgname"
  ln -s "/usr/lib/R/library/$_pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname"
}
