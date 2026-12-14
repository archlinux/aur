# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=BatchQC
_pkgver=2.10.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Batch Effects Quality Control Software"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('MIT')
depends=(
  r-data.table
  r-deseq2
  r-dplyr
  r-ebseq
  r-ggdendro
  r-ggnewscale
  r-ggplot2
  r-limma
  r-matrixstats
  r-pheatmap
  r-rcolorbrewer
  r-reader
  r-reshape2
  r-scran
  r-shiny
  r-summarizedexperiment
  r-sva
  r-tibble
  r-tidyr
  r-tidyverse
  r-shinythemes
  r-s4vectors
  r-shinyjs
  r-edger
  r-fnn
  r-ggpubr
  r-harman
  r-umap
)
optdepends=(
  r-biocmanager
  r-biocstyle
  r-bladderbatch
  r-curatedtbdata
  r-devtools
  r-knitr
  r-lintr
  r-multiassayexperiment
  r-plotly
  r-rmarkdown
  r-spelling
  r-testthat
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('33a537b472b6e28a1f26900f5f7b80cf')
b2sums=('af8191c0ecfa1bfb9d3e25878b34b08050c56079b50fc7f463c0cfc86522659d12ff541b5fde4f6401cd56f1ce2b60096c02b102633b22a2021ae95af8e56c24')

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
