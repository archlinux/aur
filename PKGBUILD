# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>

_pkgname=truncreg
_pkgver=0.3-0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Truncated Gaussian Regression Models"
arch=(any)
url="https://cran.r-project.org/package=$_pkgname"
license=('GPL-2.0-only OR GPL-3.0-only')
depends=(
  r-maxlik
)
optdepends=(
  r-crch
  r-distributions3
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('c53950e7845ffcee72eeac08c34b2778')
b2sums=('2bfac4be7faec30599268deb8c6b7c0650ba0df18cf8b8e0d3b812d5688ab5450099c50f0e4df652124553fd4bc805dd4380a2534791c526d0d13f37c36b9cd4')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
