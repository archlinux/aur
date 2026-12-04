# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>
# Contributor: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=spicyR
_pkgver=2.0.2
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Test Changes in the Co-Localisation of Cell Types Between Groups of Patients"
arch=(x86_64)
url="https://bioconductor.org/packages/$_pkgname"
license=('GPL-2.0-or-later')
depends=(
  r-biocparallel
  r-ggplot2
  r-rcpp
  r-rhpcblasctl
  r-s4vectors
)
makedepends=(
  r-rcppeigen
)
optdepends=(
  r-biocstyle
  r-clubsandwich
  r-coxme
  r-dbi
  r-dplyr
  r-duckdb
  r-knitr
  r-lme4
  r-lmertest
  r-mvtnorm
  r-plotly
  r-rarr
  r-rmarkdown
  r-scam
  r-singlecellexperiment
  r-spatialdatar
  r-spatialdatasets
  r-spatialexperiment
  r-spatstat.explore
  r-spatstat.geom
  r-summarizedexperiment
  r-testthat
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('edbee83354d5ea11d1f9cf47e93e3c1f')
b2sums=('28ca1f67c43fa2b07d79bfc565e18b2aa79922f900259d28724751e312d09c7172f6521b72075a4fa1afa0ee0d196781b820d0698bee86bc241b7aa1f6605960')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
