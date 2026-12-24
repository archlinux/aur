# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>
# Contributor: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=spicyR
_pkgver=2.0.7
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
md5sums=('a79e5d53823daa38f928404866dbff1d')
b2sums=('1bdc170a88a3a027309c6218e2c7d9b07dea644bbac83ba87967ea6e09e4654d3f7da9c831ff0174e7a5ae840fb8b272cf3295170294952f30b67c16c2da05d2')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
