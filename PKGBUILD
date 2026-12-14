# Maintainer: Adityarup Laha <me@adityaruplaha.me>

_pkgname=sparklyr
_pkgver=1.9.7
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=2
pkgdesc="R Interface to Apache Spark"
arch=(any)
url="https://cran.r-project.org/package=$_pkgname"
license=('Apache-2.0')
depends=(
  r-config
  r-dbi
  r-dbplyr
  r-dplyr
  r-generics
  r-globals
  r-glue
  r-httr
  r-jsonlite
  r-openssl
  r-purrr
  r-rlang
  r-rstudioapi
  r-tidyr
  r-tidyselect
  r-uuid
  r-vctrs
  r-withr
  r-xml2
)
optdepends=(
  r-arrow
  r-broom
  r-diffobj
  r-foreach
  r-ggplot2
  r-iterators
  r-janeaustenr
  r-lahman
  r-mlbench
  r-nycflights13
  r-parsnip
  r-r2d3
  r-r6
  r-rcurl
  r-reshape2
  r-rprojroot
  r-shiny
  r-testthat
  'java-runtime: connecting to a local Spark'
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('2d0f7eae0fe6200b3d3667a2b5e760ab')
b2sums=('eadf6f661d0ba869893ae3f8693c762b34e83ae97216082bccdda7d45d6ff483899ec5f1fd8708994d5e59818d83bb0a0ac5377172744cb3b078aa2225c9d101')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
