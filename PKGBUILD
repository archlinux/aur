# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=scRNAseq
_pkgver=2.27.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Collection of Public Single-Cell RNA-Seq Datasets"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('CC0-1.0')
depends=(
  r-alabaster.base
  r-alabaster.matrix
  r-alabaster.sce
  r-annotationdbi
  r-annotationhub
  r-biocgenerics
  r-dbi
  r-delayedarray
  r-ensembldb
  r-experimenthub
  r-genomicfeatures
  r-genomicranges
  r-gypsum
  r-jsonlite
  r-rsqlite
  r-s4vectors
  r-singlecellexperiment
  r-sparsearray
  r-summarizedexperiment
)
optdepends=(
  r-biocmanager
  r-biocstyle
  r-jsonvalidate
  r-knitr
  r-rmarkdown
  r-testthat
)
source=("https://bioconductor.org/packages/release/data/experiment/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('7a5362dcb84a9816ced784346ead101f')
b2sums=('4f8dde02018743f802e85dd5929235b34781f3495af56bca7098ee4bad66806b08abc1a2a6e1d11c70b45619d9ba5568db4829ae3ebc4a30b5b320a4b25de90b')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
