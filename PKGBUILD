# Maintainer: Adityarup Laha <me@adityaruplaha.me>

_pkgname=SimpleUpset
_pkgver=0.1.6
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Create Upset Plots"
arch=(any)
url="https://cran.r-project.org/package=$_pkgname"
license=('GPL-3.0-only')
depends=(
  r-dplyr
  r-ggplot2
  r-patchwork
  r-rlang
  r-s7
  r-scales
  r-tidyr
  r-tidyselect
)
optdepends=(
  r-knitr
  r-pander
  r-pkgdown
  r-testthat
  r-tidyverse
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('8bd9fdd972b7c1391617476beb97ce00')
b2sums=('0a5dd6f664ced19703d8cbf27cce75310cee9702f8a3e4962d8b237a8b5d4bdea7566236760e408ee7b6667d9f887f38b2e6858d2d166e841a014e49b31ae27f')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
