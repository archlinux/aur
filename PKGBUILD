# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=OUTRIDER
_pkgver=1.32.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="OUTlier in RNA-Seq fInDER"
arch=(x86_64)
url="https://bioconductor.org/packages/$_pkgname"
license=('MIT')
depends=(
  blas
  r-bbmisc
  r-biocgenerics
  r-biocparallel
  r-data.table
  r-deseq2
  r-generics
  r-genomicfeatures
  r-genomicranges
  r-ggplot2
  r-ggrepel
  r-heatmaply
  r-iranges
  r-matrixstats
  r-pcamethods
  r-pheatmap
  r-plotly
  r-plyr
  r-pracma
  r-prroc
  r-rcolorbrewer
  r-reshape2
  r-rmtstat
  r-s4vectors
  r-scales
  r-summarizedexperiment
  r-txdbmaker
)
makedepends=(
  r-rcpp
  r-rcpparmadillo
)
optdepends=(
  r-annotationdbi
  r-beeswarm
  r-biocstyle
  r-biovizbase
  r-covr
  r-genomeinfodb
  r-ggbio
  r-knitr
  r-org.hs.eg.db
  r-rmariadb
  r-rmarkdown
  r-testthat
  r-txdb.hsapiens.ucsc.hg19.knowngene
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('1ea6b25ccfd926a1627181467b1f061f')
b2sums=('e01d9d59cc4d0cfe4c76d9a583dc1714bb85317a4a82e018558b19d7dc52ac7952400750ba6b9eb1b5a003688ec68df536adfd1e7088ad65eb5a06566dc73459')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"

  install -d "$pkgdir/usr/share/licenses/$pkgname"
  ln -s "/usr/lib/R/library/$_pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname"
}
