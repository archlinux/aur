# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>

_pkgname=gDR
_pkgver=1.12.2
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Umbrella package for R packages in the gDR suite"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('Artistic-2.0')
depends=(
  r-bumpymatrix
  r-checkmate
  r-data.table
  r-gdrcore
  r-gdrimport
  r-gdrutils
  r-multiassayexperiment
  r-qs2
  r-rmarkdown
  r-s4vectors
  r-summarizedexperiment
  r-whisker
)
checkdepends=(
  r-gdrtestdata
  r-mockery
  r-testthat
)
optdepends=(
  r-biocstyle
  r-futile.logger
  r-gdrstyle
  r-gdrtestdata
  r-ggplot2
  r-kableextra
  r-knitr
  r-markdown
  r-mockery
  r-patchwork
  r-purrr
  r-rcolorbrewer
  r-stringr
  r-summarytools
  r-testthat
  r-writexl
  r-yaml
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('01a0f54a7d910a6bf3ed3a07a2b15d14')
b2sums=('41126184ef5e0e5940ccf7421fca8facb113f8cb545a0f01329fc811d286420a92cde7af5507e5490a325745ed7912dd9dcdb126cbd4245772051a74b80ee8ed')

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
