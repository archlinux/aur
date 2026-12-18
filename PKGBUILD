# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>

_pkgname=canvasXpress
_pkgver=1.76.0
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
  r-ggdist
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
  r-treemapify
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('602c565d6015b9c6d185ff754133f9b2')
b2sums=('82281c91f6d5b10e17d295aee863af03da2b1f22248339051ce4a95154f5a3204894f648ac7e7c6c8b88b4a9a1d6ecc0752bbf01b988fc589a9e4be5a4062001')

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
