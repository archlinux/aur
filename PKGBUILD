# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=FLAMES
_pkgver=2.8.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Full Length Analysis of Mutations and Splicing in long read RNA-seq data"
arch=(x86_64)
url="https://bioconductor.org/packages/$_pkgname"
license=('GPL-3.0-or-later')
depends=(
  r-abind
  r-bambu
  r-basilisk
  r-biocgenerics
  r-biocparallel
  r-biostrings
  r-circlize
  r-cli
  r-complexheatmap
  r-cowplot
  r-crew
  r-dplyr
  r-genomicalignments
  r-genomicfeatures
  r-genomicranges
  r-ggplot2
  r-gridextra
  r-igraph
  r-iranges
  r-jsonlite
  r-magick
  r-magrittr
  r-matrixgenerics
  r-r.utils
  r-rcolorbrewer
  r-readr
  r-reticulate
  r-rsamtools
  r-rtracklayer
  r-s4arrays
  r-s4vectors
  r-scater
  r-scatterpie
  r-scran
  r-scrapper
  r-scuttle
  r-seqinfo
  r-shortread
  r-singlecellexperiment
  r-spatialexperiment
  r-stringr
  r-summarizedexperiment
  r-tibble
  r-tidyr
  r-tidyselect
  r-withr
  bzip2
  curl
  xz
  zlib
)
makedepends=(
  r-rcpp
  r-rhtslib
  r-testthat
)
optdepends=(
  r-biocstyle
  r-geoquery
  r-ggrastr
  r-knitr
  r-rmarkdown
  r-testthat
  r-uwot
  r-xml2
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('005c1a28085e0028825f060529222d2d')
b2sums=('d0ea3c399776fc40aeaa63bd339fc054e731f61cd3711baca1edba895983b9f680d9480df188294ad7862d21e598b7748a8b050b00e8f20f9e469dfdcfd79d0b')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
