# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>
# Contributor: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=spicyR
_pkgver=1.99.56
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
md5sums=('fa81ab1764fc79a98cf613b2eafc359f')
b2sums=('6e8d6ade4b0528d8ad3cceff773b16fbbae543937a6d69e52536e1f8ac5414dec9193b04f0ccb583825578befeabca194271feae7a5c913ab52c7b57767f405d')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
