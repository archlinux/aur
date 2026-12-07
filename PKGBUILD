# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=tweedie
_pkgver=3.3.1
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Evaluation of Tweedie Exponential Family Models"
arch=(x86_64)
url="https://cran.r-project.org/package=$_pkgname"
license=('GPL-2.0-or-later')
depends=(
  r-lifecycle
  r-statmod
)
makedepends=(
  gcc-fortran
)
optdepends=(
  r-glm2
  r-knitr
  r-rmarkdown
  r-testthat
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('87241f0982c097c3a2b0caf76bae05b9')
b2sums=('518f6d6d7ab80355a30b7ad9a1deea51002737039771d1cb6693f8e233b66f0045ce031e3a6e379bdf6229b073f62ccad507a2ad8748afe30ccc8ad99019609b')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
