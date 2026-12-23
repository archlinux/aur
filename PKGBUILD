# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>

_pkgname=ggstatsplot
_pkgver=1.1.4
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="'ggplot2' Based Plots with Statistical Details"
arch=(any)
url="https://cran.r-project.org/package=$_pkgname"
license=('MIT')
depends=(
  r-correlation
  r-datawizard
  r-dplyr
  r-forcats
  r-ggcorrplot
  r-ggplot2
  r-ggrepel
  r-ggside
  r-ggsignif
  r-glue
  r-insight
  r-paletteer
  r-parameters
  r-patchwork
  r-performance
  r-purrr
  r-rlang
  r-statsexpressions
  r-tidyr
)
optdepends=(
  r-afex
  r-bayesfactor
  r-bayestestr
  r-gapminder
  r-knitr
  r-lme4
  r-metabma
  r-metafor
  r-metaplus
  r-patrick
  r-psych
  r-rmarkdown
  r-rstantools
  r-testthat
  r-tibble
  r-vdiffr
  r-withr
  r-wrs2
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('a5bd4dd5ec7fee342a7dcac5bd652db4')
b2sums=('fc475339c28aa7a8a5183834c8255db23246cd6d0f4d584c27080d0f9309b51522d85e4ab7bad85d5f9bd8b202b69565b97fa867518afba84692c93b318f764a')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"

  install -d "$pkgdir/usr/share/licenses/$pkgname"
  ln -s "/usr/lib/R/library/$_pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname"
}
