# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>

_pkgname=canvasXpress
_pkgver=1.74.3
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Visualization Package for CanvasXpress in R"
arch=(any)
url="https://cran.r-project.org/package=$_pkgname"
license=('GPL-3.0-only')
depends=(
  r-htmltools
  r-htmlwidgets
  r-httr
  r-jsonlite
)
checkdepends=(
  r-canvasxpress.data
  r-dplyr
  r-ggh4x
  r-ggpattern
  r-ggplot2
  r-readr
  r-shiny
  r-stringr
  r-testthat
)
optdepends=(
  r-canvasxpress.data
  r-dplyr
  r-dt
  r-ggalluvial
  r-ggally
  r-ggh4x
  r-ggpattern
  r-ggplot2
  r-ggpubr
  r-glue
  r-knitr
  r-limma
  r-patchwork
  r-png
  r-readr
  r-repr
  r-rlang
  r-rmarkdown
  r-s7
  r-scales
  r-shiny
  r-stringr
  r-survminer
  r-testthat
  r-tibble
  r-tidyr
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('725487b6a69aae111ea18bb162a21cff')
b2sums=('933ac7d57e08cb51cc0847f0739a76ebd3f173c32bbced5ae0f3f56025af47805f6402a3d4c6b33024fd3ea65b29bf4867dd4784b04e0970945a373dd09cd859')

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
