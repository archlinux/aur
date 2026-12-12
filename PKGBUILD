# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>

_pkgname=RegionalST
_pkgver=1.12.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Investigating regions of interest and performing regional cell type-specific analysis with spatial transcriptomics data"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('GPL-3.0-only')
depends=(
  r-assertthat
  r-bayesspace
  r-biocstyle
  r-colorspace
  r-dplyr
  r-fgsea
  r-ggplot2
  r-gridextra
  r-magrittr
  r-rcolorbrewer
  r-s4vectors
  r-scater
  r-seurat
  r-shiny
  r-singlecellexperiment
  r-summarizedexperiment
  r-tibble
  r-toast
)
checkdepends=(
  r-testthat
)
optdepends=(
  r-gplots
  r-knitr
  r-rmarkdown
  r-testthat
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('8bff7aaa2bf1a80a730c676bfcd86e91')
b2sums=('8b8e7a53019c4d40cc17a631cbb598b66e488a6abe762aad46eb5b1afedceef8d93ec2c11bb934301eeeff60dc66bd92ee0f60468c9aa555f456e3d4fa4c272a')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

check() {
  cd "$_pkgname/tests"
  R_LIBS="$srcdir/build" NOT_CRAN=true Rscript --vanilla testthat.R
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
