# Maintainer: Adityarup Laha <me@adityaruplaha.me>

_pkgname=BulkSignalR
_pkgver=1.6.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Infer Ligand-Receptor Interactions from bulk expression"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('CECILL-2.1')
depends=(
  r-biocfilecache
  r-circlize
  r-cli
  r-complexheatmap
  r-curl
  r-doparallel
  r-foreach
  r-ggalluvial
  r-ggplot2
  r-ggrepel
  r-glmnet
  r-gridextra
  r-httr2
  r-igraph
  r-jsonlite
  r-matrixstats
  r-multtest
  r-orthogene
  r-rann
  r-rcurl
  r-rlang
  r-rtsne
  r-scales
  r-spatialexperiment
  r-stabledist
  r-summarizedexperiment
)
optdepends=(
  r-knitr
  r-markdown
  r-rmarkdown
  r-stexampledata
  r-testthat
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('94ddde51dcb28780323b21dbae076b2a')
b2sums=('0dafa224f580cff8d8f0380fda3255100419de5e5b5f1609a91eb8e6e2e0b0076bad061da5a038836a3ec3522c7aadaf6734e8b7bb35f957863ffc2dffa43844')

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
