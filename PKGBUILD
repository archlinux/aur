# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>
# Contributor: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=spicyR
_pkgver=2.0.3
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
md5sums=('390cb7d25f693969b797d5efbc8227fe')
b2sums=('5abde6ed884fbe032c607dd336de56c716f63b00f944ce2fd7d9b9893c2bccfe853b937e998ae3cac509d784729fc989fc810fed6b696a6f82be1ec0c5e0a23c')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
