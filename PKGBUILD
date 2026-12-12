# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=MOSim
_pkgver=2.10.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Multi-Omics Simulation (MOSim)"
arch=(x86_64)
url="https://bioconductor.org/packages/$_pkgname"
license=('GPL-3.0-only')
depends=(
  r-dplyr
  r-edger
  r-ggplot2
  r-hiddenmarkov
  r-iranges
  r-lazyeval
  r-matrixstats
  r-rcpp
  r-rlang
  r-s4vectors
  r-scran
  r-seurat
  r-signac
  r-stringi
  r-stringr
  r-zoo
)
makedepends=(
  r-cpp11
)
optdepends=(
  r-biobase
  r-biocstyle
  r-bluster
  r-decor
  r-igraph
  r-knitr
  r-leiden
  r-markdown
  r-purrr
  r-rmarkdown
  r-rsamtools
  r-scales
  r-scater
  r-singlecellexperiment
  r-testthat
  r-tibble
  r-tidyr
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('acbbb844c2ea0e4fdd1287f8d66681b3')
b2sums=('de0c623e35cce3a67089a669a041c3808fe95589ab39161e9f2cdb958a4962e4c8634e6c87537ace26f3e0bb61e2d43468563f6c7b1940a466316e0beecc546a')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
