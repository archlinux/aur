# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=POMA
_pkgver=1.24.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Tools for Omics Data Analysis"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('GPL-3.0-only')
depends=(
  r-broom
  r-caret
  r-complexheatmap
  r-dbscan
  r-deseq2
  r-dplyr
  r-fgsea
  r-fsa
  r-ggcorrplot
  r-ggplot2
  r-ggrepel
  r-glmnet
  r-impute
  r-janitor
  r-limma
  r-lme4
  r-magrittr
  r-mixomics
  r-msigdbr
  r-multcomp
  r-purrr
  r-randomforest
  r-rankprod
  r-rlang
  r-summarizedexperiment
  r-sva
  r-tibble
  r-tidyr
  r-uwot
  r-vegan
)
optdepends=(
  r-biocstyle
  r-covr
  r-ggraph
  r-ggtext
  r-knitr
  r-patchwork
  r-plotly
  r-testthat
  r-tidyverse
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('120d6be8eb0d0884a391b407e885b9ff')
b2sums=('fdc272e8d80d86f470a62a60eb067dacf2d0d543495f160cdbdd3001fc0bd262e113a0b9f6cec5086b69bc70229e1affe75578043fb6dba467ecd063a1c9e953')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
