# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>

_pkgname=scBubbletree
_pkgver=1.16.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Quantitative visual exploration of scRNA-seq data"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('GPL-3.0-only')
depends=(
  r-ape
  r-biocparallel
  r-dplyr
  r-ggplot2
  r-ggtree
  r-patchwork
  r-proxy
  r-reshape2
  r-scales
  r-seurat
)
checkdepends=(
  r-testthat
)
optdepends=(
  r-biocstyle
  r-knitr
  r-singlecellexperiment
  r-testthat
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('dd22f753e6d8405fe6eb495fcb8fa10d')
b2sums=('6e57b2e36024e83e7ccf9a09bf7c6ec67c74eda07188997492dae0cab43a0278158259ef912705c08fe8134db8ee94635f2651831a3950a4ef393e55774ab351')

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
