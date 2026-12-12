# Maintainer: Adityarup Laha <me@adityaruplaha.me>

_pkgname=treelayout
_pkgver=0.1.2
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Tree Layout Algorithms for Phylogenetic Trees and Other Tree-Like Structures"
arch=(x86_64)
url="https://cran.r-project.org/package=$_pkgname"
license=('Artistic-2.0')
depends=(
  r-ape
  r-dplyr
  r-rcpp
  r-rlang
  r-tibble
  r-tidytree
)
optdepends=(
  r-igraph
  r-testthat
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('105daa694fa03f84d0f33dafc47bf8ea')
b2sums=('835022c65f603e9660eec08b799b0ca97073bcfa07e123c01cf89b044a1802f0245f81305ba01bc7899493eae180f023c8086029b1ea9c9dd40ea76f313c24e2')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
