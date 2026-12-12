# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>

_pkgname=Statial
_pkgver=1.16.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="A package to identify changes in cell state relative to spatial associations"
arch=(x86_64)
url="https://bioconductor.org/packages/$_pkgname"
license=('GPL-3.0-only')
depends=(
  r-biocparallel
  r-data.table
  r-dplyr
  r-edger
  r-ggplot2
  r-limma
  r-ranger
  r-rcpp
  r-rhpcblasctl
  r-singlecellexperiment
  r-spatialexperiment
  r-spatstat.geom
  r-spicyr
  r-stringr
  r-summarizedexperiment
  r-tibble
  r-tidyr
)
checkdepends=(
  r-testthat
)
optdepends=(
  r-biocstyle
  r-classifyr
  r-ggsurvfit
  r-knitr
  r-lisaclust
  r-plotly
  r-testthat
  r-treekor
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('c070be801068227772ff3720702a588f')
b2sums=('958e566f71fefa58f160720e14f9817c68ef141e3cdb037f4ff40a35ce588ed307deab4ea903782efa889f5a3332c864e7a216068e16db7c275174b7fc074b92')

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
