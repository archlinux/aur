# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>

_pkgname=scider
_pkgver=1.12.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Spatial cell-type inter-correlation by density in R"
arch=(x86_64)
url="https://bioconductor.org/packages/$_pkgname"
license=('GPL-3.0-only')
depends=(
  r-arrow
  r-biocneighbors
  r-dbscan
  r-dropletutils
  r-ggplot2
  r-hexbin
  r-hexdensity
  r-igraph
  r-irlba
  r-isoband
  r-janitor
  r-knitr
  r-lwgeom
  r-patchwork
  r-pheatmap
  r-plotly
  r-s4vectors
  r-sf
  r-shiny
  r-singlecellexperiment
  r-spatialexperiment
  r-spatialpack
  r-spatstat.explore
  r-spatstat.geom
  r-summarizedexperiment
  r-uwot
  r-withr
)
checkdepends=(
  r-edger
  r-testthat
)
optdepends=(
  r-edger
  r-rbioformats
  r-testthat
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('10a2cbba287495a4d6ff791b02641210')
b2sums=('bc03291f219c5e21262b5e3b8bb0c69e9f624349929c0691607c591ab351cc2d8871db78d045f9181b21f5c52f684d574fc013e2e769aea6be492ee17432bf2e')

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
