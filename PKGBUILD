# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=escape
_pkgver=2.10.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Easy single-cell analysis platform for enrichment"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('MIT')
depends=(
  r-ggdist
  r-ggplot2
  r-matrixgenerics
  r-summarizedexperiment
)
optdepends=(
  r-aucell
  r-biocparallel
  r-biocstyle
  r-delayedmatrixstats
  r-dplyr
  r-fgsea
  r-ggpointdensity
  r-ggraph
  r-ggridges
  r-gseabase
  r-gsva
  r-hexbin
  r-igraph
  r-irlba
  r-knitr
  r-msigdb
  r-patchwork
  r-plaid
  r-rlang
  r-rmarkdown
  r-s4vectors
  r-scran
  r-seurat
  r-seuratobject
  r-singlecellexperiment
  r-spatialexperiment
  r-spelling
  r-stringr
  r-testthat
  r-ucell
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('3255af9ec597458ab45086486b75c416')
b2sums=('8bb86cd449b53237f102e95808743eb959dfe650ca1cafaeb047b0553bf4f0219ee93395dcd313d96caaf43c638cfc3c6b8461bd051f8313505a6cfbfe925fa6')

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
