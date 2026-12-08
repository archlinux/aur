# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=SEtools
_pkgver=1.28.0
pkgname=r-${_pkgname,,}
pkgver=1.28.0
pkgrel=1
pkgdesc='SEtools: tools for working with SummarizedExperiment'
arch=('any')
url="https://bioconductor.org/packages/${_pkgname}"
license=('GPL')
depends=(
  r
  r-biocparallel
  r-circlize
  r-data.table
  r-deseq2
  r-edger
  r-openxlsx
  r-pheatmap
  r-s4vectors
  r-sechm
  r-summarizedexperiment
  r-sva
)
optdepends=(
  r-biocstyle
  r-ggplot2
  r-knitr
  r-rmarkdown
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
sha256sums=('6d9cfd1b0d2f1bc821f607ae0e17443899f3b94445e6d6da02c585c116315440')

build() {
  R CMD INSTALL ${_pkgname}_${_pkgver}.tar.gz -l "${srcdir}"
}

package() {
  install -dm0755 "${pkgdir}/usr/lib/R/library"
  cp -a --no-preserve=ownership "${_pkgname}" "${pkgdir}/usr/lib/R/library"
}
# vim:set ts=2 sw=2 et:
