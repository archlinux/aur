# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=ExpressionAtlas
_pkgver=2.6.0
pkgname=r-${_pkgname,,}
pkgver=2.6.0
pkgrel=1
pkgdesc='Download datasets from EMBL-EBI Expression Atlas'
arch=('any')
url="https://bioconductor.org/packages/${_pkgname}"
license=('GPL')
depends=(
  r
  r-biobase
  r-biocstyle
  r-circlize
  r-complexheatmap
  r-dplyr
  r-edger
  r-genefilter
  r-ggplot2
  r-gplots
  r-hdf5array
  r-httr
  r-jsonlite
  r-limma
  r-rcurl
  r-reshape2
  r-s4vectors
  r-singlecellexperiment
  r-summarizedexperiment
  r-tidyr
  r-viridis
  r-xml
  r-xml2
  r-yaml
  r-zellkonverter
)
optdepends=(
  r-knitr
  r-rmarkdown
  r-testthat
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
sha256sums=('ae83b8f13f9a84d7b822e19c507ad050eb7ed30be9c443f2cb7fb9f923a4296c')

build() {
  R CMD INSTALL ${_pkgname}_${_pkgver}.tar.gz -l "${srcdir}"
}

package() {
  install -dm0755 "${pkgdir}/usr/lib/R/library"
  cp -a --no-preserve=ownership "${_pkgname}" "${pkgdir}/usr/lib/R/library"
}
# vim:set ts=2 sw=2 et:
