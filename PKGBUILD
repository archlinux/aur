# Maintainer: Adityarup Laha <me@adityaruplaha.me>

_pkgname=tidyprint
_pkgver=1.2.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Custom Print Methods for SummarizedExperiment"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('GPL-3.0-only')
depends=(
  r-cli
  r-dplyr
  r-fansi
  r-magrittr
  r-pillar
  r-pkgconfig
  r-purrr
  r-rlang
  r-s4vectors
  r-stringr
  r-summarizedexperiment
  r-tibble
  r-tidyr
  r-vctrs
)
optdepends=(
  r-airway
  r-biocstyle
  r-knitr
  r-pasilla
  r-rmarkdown
  r-testthat
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('c20191769a9f5e99d2f595e5500820a5')
b2sums=('0ef7a44ccc336fc86d652a58af658ba29bd94cbbff6428320efd3b2a820a479720cbe2006bdc75116723c09232a6e15721788aa336668d0424cda089f7798961')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
