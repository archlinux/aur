# Maintainer: Adityarup Laha <me@adityaruplaha.me>

_pkgname=HiCParser
_pkgver=1.6.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Parser for HiC data in R"
arch=(x86_64)
url="https://bioconductor.org/packages/$_pkgname"
license=('LGPL-2.0-or-later')
depends=(
  r-biocgenerics
  r-data.table
  r-genomicranges
  r-gtools
  r-interactionset
  r-pbapply
  r-rcpp
  r-s4vectors
  r-seqinfo
  r-summarizedexperiment
  zlib
)
optdepends=(
  r-biocstyle
  r-knitr
  r-rhdf5
  r-sessioninfo
  r-testthat
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('a1638893c9c1b919eac83d3eae7ba06a')
b2sums=('e6abf152c490d41395082f0f2ca098106398160c240b3434e36e33e41c374a35a09c072977a6e00dffbefbe95755e87a74ec8c298e852642f7d8e6be481f7241')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
