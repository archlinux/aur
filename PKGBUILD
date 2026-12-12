# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=scRepertoire
_pkgver=2.10.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="A toolkit for single-cell immune receptor profiling"
arch=(x86_64)
url="https://bioconductor.org/packages/$_pkgname"
license=('MIT')
depends=(
  r-biocparallel
  r-dplyr
  r-ggalluvial
  r-ggdendro
  r-ggplot2
  r-ggraph
  r-igraph
  r-immapex
  r-inext
  r-lifecycle
  r-purrr
  r-quantreg
  r-rcpp
  r-rjson
  r-rlang
  r-s4vectors
  r-seuratobject
  r-singlecellexperiment
  r-summarizedexperiment
  r-tidygraph
)
optdepends=(
  r-biocmanager
  r-biocstyle
  r-circlize
  r-dowser
  r-knitr
  r-peptides
  r-rmarkdown
  r-scales
  r-scater
  r-seurat
  r-spelling
  r-testthat
  r-withr
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('dfe4b13ca5bbbd89440c6b0a66af11d4')
b2sums=('475772e507297e7d85ab156243bb548ffa5168602d5463c9d46c896c12be504c3a61b22f4a7fa354e9d1bd2c21e64cdbe9cbf90fc096fa45fe9e9a1ad372a4ae')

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
