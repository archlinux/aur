# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=BgeeCall
_pkgver=1.30.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Automatic RNA-Seq present/absent gene expression calls generation"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('GPL-3.0-only')
depends=(
  r-annotationdbi
  r-biostrings
  r-curl
  r-data.table
  r-dplyr
  r-genomicfeatures
  r-ggplot2
  r-iranges
  r-jsonlite
  r-rcurl
  r-readr
  r-rhdf5
  r-rslurm
  r-rsqlite
  r-rtracklayer
  r-scales
  r-sjmisc
  r-spatstat.univar
  r-stringr
  r-txdbmaker
  r-tximport
)
optdepends=(
  r-annotationhub
  r-genomeinfodb
  r-httr
  r-knitr
  r-rmarkdown
  r-testthat
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('3e69aaaf36d41bcf19b7e11794b4269b')
b2sums=('4a49700c7e020fa83cc297be42655645b56ecd716a867f2124da3b74a459c82dd921d3ec56ff671c944e3d858f3b1cc80420ee1e66ba072237310bc45893a184')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
