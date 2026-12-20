# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=AnVIL
_pkgver=1.26.2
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
md5sums=('0cc4bfff8abfc39da09966bf76e9b48a')
b2sums=('5ab42a16b7d0e3c45509b93d746aecac8b81609e43cfde23fa9965dcc674d40a40cbcfab5943e53f59c3aa69a8d368f1273d62317539bbf53572df25a1f2bced')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
