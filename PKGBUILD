# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>

_pkgname=signifinder
_pkgver=1.16.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Collection and implementation of public transcriptional cancer signatures"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('AGPL-3.0-only')
depends=(
  r-annotationdbi
  r-biocgenerics
  r-complexheatmap
  r-consensusov
  r-cowplot
  r-dgeobj.utils
  r-dplyr
  r-ensembldb
  r-ggplot2
  r-ggridges
  r-gsva
  r-iranges
  r-legendry
  r-magrittr
  r-matrixstats
  r-maxstat
  r-openair
  r-org.hs.eg.db
  r-patchwork
  r-rcolorbrewer
  r-scales
  r-spatialexperiment
  r-summarizedexperiment
  r-survminer
  r-txdb.hsapiens.ucsc.hg19.knowngene
  r-txdb.hsapiens.ucsc.hg38.knowngene
  r-viridis
)
checkdepends=(
  r-edger
  r-testthat
)
optdepends=(
  r-biocstyle
  r-edger
  r-kableextra
  r-knitr
  r-limma
  r-testthat
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('be227e422e53e711e578b9f9094dae25')
b2sums=('5a6b959b1d67441194cedc87cf561835d2e092b1b29f75d069821ae86d713727c42b6801e231a00ee7d8db15d400c307d98b3778bec652ad3630d2cdf8cc311b')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

check() {
  cd "$_pkgname/tests"
  R_LIBS="$srcdir/build" NOT_CRAN=true Rscript --vanilla testthat.R
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
