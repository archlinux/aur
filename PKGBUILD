# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=echarts4r
_pkgver=0.6.0
pkgname=r-${_pkgname,,}
pkgver=0.6.0
pkgrel=1
pkgdesc="Create Interactive Graphs with 'Echarts JavaScript' Version 5"
arch=('any')
url="https://cran.r-project.org/package=${_pkgname}"
license=('Apache')
depends=(
  r
  r-broom
  r-cli
  r-corrplot
  r-countrycode
  r-crosstalk
  r-dplyr
  r-htmltools
  r-htmlwidgets
  r-jsonlite
  r-purrr
  r-rlang
  r-rstudioapi
  r-scales
  r-shiny
)
optdepends=(
  r-covr
  r-data.tree
  r-knitr
  r-leaflet
  r-rmarkdown
  r-testthat
  r-tibble
  r-tidyr
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
sha256sums=('ce50ca7d346969b99d4fae7db80cd8cf7e2f378a59f80d1760718928416d1f2c')

build() {
  R CMD INSTALL ${_pkgname}_${_pkgver}.tar.gz -l "${srcdir}"
}

package() {
  install -dm0755 "${pkgdir}/usr/lib/R/library"
  cp -a --no-preserve=ownership "${_pkgname}" "${pkgdir}/usr/lib/R/library"
}
# vim:set ts=2 sw=2 et:
