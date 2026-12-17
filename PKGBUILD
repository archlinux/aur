# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=minpack.lm
_pkgver=1.3-0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="R Interface to the Levenberg-Marquardt Nonlinear Least-Squares Algorithm Found in MINPACK, Plus Support for Bounds"
arch=(x86_64)
url="https://cran.r-project.org/package=$_pkgname"
license=('GPL-3.0-only')
depends=(
  blas
  r
)
makedepends=(
  gcc-fortran
)
optdepends=(
  r-knitr
  r-rmarkdown
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('778ee975bcb1b20f4200bc1ccedbe276')
b2sums=('465cb7cbc06c6b6c969d0e43db44399b1157f5bd8b8b5f5e117ed5c99f850e427d0060b587a29d6df096f382de3a30f003f4493be6dee46225090820e94b892b')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
