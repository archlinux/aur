# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=AnVIL
_pkgver=1.25.4
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Bioconductor on the AnVIL compute environment"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('Artistic-2.0')
depends=(
  r-anvilbase
  r-biocbaseutils
  r-digest
  r-dplyr
  r-dt
  r-futile.logger
  r-gcptools
  r-htmltools
  r-httr
  r-jsonlite
  r-keyring
  r-miniui
  r-rapiclient
  r-shiny
  r-tibble
  r-yaml
)
optdepends=(
  r-biocstyle
  r-devtools
  r-knitr
  r-readr
  r-rmarkdown
  r-testthat
  r-withr
  r-anvilaz
  r-anvilgcp
  r-lifecycle
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('55ef5247fbf0cf291794c15e7dd7ea79')
b2sums=('2eb1d6d27edf6313530ec5d63144b64c450accfcadf23acba0dfda1d6434c841f78deb1674270c38a72ac01775137c2e11b1f19ad02f58a3c2956320b49788e8')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
