# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=msPurity
_pkgver=2.0.0
pkgname=r-${_pkgname,,}
pkgver=2.0.0
pkgrel=1
pkgdesc='Automated Evaluation of Precursor Ion Purity for Mass Spectrometry Based Fragmentation in Metabolomics'
arch=('any')
url="https://bioconductor.org/packages/${_pkgname}"
license=('GPL')
depends=(
  r
  r-arrow
  r-biocfilecache
  r-biocgenerics
  r-biocparallel
  r-dbi
  r-dbplyr
  r-dosnow
  r-dplyr
  r-duckdb
  r-fastcluster
  r-foreach
  r-ggplot2
  r-iranges
  r-jsonlite
  r-magrittr
  r-msbackendparquet
  r-msexperiment
  r-mzr
  r-plyr
  r-protgenerics
  r-rcpp
  r-reshape2
  r-rsqlite
  r-s4vectors
  r-spectra
  r-stringr
)
optdepends=(
  r-biocstyle
  r-camera
  r-knitr
  r-msnbase
  r-mspuritydata
  r-rmarkdown
  r-rmysql
  r-rpostgres
  r-testthat
  r-xcms
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
sha256sums=('05785071f964f35f65281ddc8eca828546bb5f30d55bd4b9df13778440a452e8')

build() {
  R CMD INSTALL ${_pkgname}_${_pkgver}.tar.gz -l "${srcdir}"
}

package() {
  install -dm0755 "${pkgdir}/usr/lib/R/library"
  cp -a --no-preserve=ownership "${_pkgname}" "${pkgdir}/usr/lib/R/library"
}
# vim:set ts=2 sw=2 et:
