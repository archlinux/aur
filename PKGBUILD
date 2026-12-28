# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=smatr
_pkgver=3.5-2
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="(Standardised) Major Axis Estimation and Testing Routines"
arch=(any)
url="https://cran.r-project.org/package=$_pkgname"
license=('GPL-3.0-or-later')
depends=(
  r-dplyr
  r-ggplot2
  r-magrittr
  r-rlang
  r-stringr
  r-tidyr
)
optdepends=(
  r-covr
  r-knitr
  r-markdown
  r-rmarkdown
  r-testthat
  r-withr
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('993f13a567920287cbf7a7b0064fe562')
b2sums=('2b665338d50d43b3c3092edfbba04ed80d8fb376d6ad1a53a751d3739fccb6a4818b0367a13c116a33c3dcc5a627b8cdc8507fc81d63a5415d7a22647416ffd7')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
