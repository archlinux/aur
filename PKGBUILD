# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=mplot
_pkgver=1.1.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Graphical Model Stability and Variable Selection Procedures"
arch=(any)
url="https://cran.r-project.org/package=$_pkgname"
license=('GPL-2.0-or-later')
depends=(
  r-bestglm
  r-dplyr
  r-furrr
  r-future
  r-ggplot2
  r-glmnet
  r-googlevis
  r-leaps
  r-plyr
  r-rlang
  r-scales
  r-shiny
  r-shinydashboard
  r-tidyr
)
optdepends=(
  r-glmulti
  r-knitr
  r-mvoutlier
  r-rhpcblasctl
  r-rmarkdown
  r-testthat
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('5699b5f49fded8f4c00aeec625ebe4a1')
b2sums=('76df4645f28a387b37d97ca79f0b86e6fae307a886e65b6ec0bc8338043a5b1d1de47cbf0907cc0c34db5a63684d9bbfdfd1d24267f1f74efb223629101c6b3c')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
