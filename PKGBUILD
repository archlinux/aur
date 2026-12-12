# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>

_pkgname=dreamlet
_pkgver=1.12.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Scalable differential expression analysis of single cell transcriptomics datasets with complex study designs"
arch=(x86_64)
url="https://bioconductor.org/packages/$_pkgname"
license=('Artistic-2.0')
depends=(
  r-ashr
  r-biocgenerics
  r-biocparallel
  r-broom
  r-data.table
  r-delayedarray
  r-delayedmatrixstats
  r-dplyr
  r-edger
  r-ggbeeswarm
  r-ggplot2
  r-ggrepel
  r-gseabase
  r-gtools
  r-iranges
  r-irlba
  r-limma
  r-mashr
  r-matrixgenerics
  r-metafor
  r-purrr
  r-rcpp
  r-rdpack
  r-reformulas
  r-remacor
  r-reshape2
  r-rlang
  r-s4arrays
  r-s4vectors
  r-scattermore
  r-singlecellexperiment
  r-sparsearray
  r-sparsematrixstats
  r-summarizedexperiment
  r-tidyr
  r-variancepartition
  r-zenith
)
makedepends=(
  r-beachmat
)
checkdepends=(
  r-muscat
  r-runit
)
optdepends=(
  r-biocstyle
  r-experimenthub
  r-knitr
  r-muscat
  r-muscdata
  r-pander
  r-rmarkdown
  r-runit
  r-scater
  r-scuttle
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('381b989adf8aa0c5a00c3ce23c5e9c5c')
b2sums=('9f7fd52a52809b4c850279736990cd39f8901a5eb8d14fff450484ab69f0020ee7a87899724a932ca3307bc1be0103e4ec9c993c9c19dba225a5e47420b749e8')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

check() {
  cd "$_pkgname/tests"
  R_LIBS="$srcdir/build" Rscript --vanilla runTests.R
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
