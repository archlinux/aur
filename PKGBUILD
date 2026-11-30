# Maintainer: Adityarup Laha <me@adityaruplaha.me>

_pkgname=treelayout
_pkgver=0.1.1
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=2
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
md5sums=('769f60ba40287b5fd7915e11eb3347b0')
b2sums=('5bca5c0526cacf9b528d37b62113b9333ed4cec06e94c72db064e252913b6ff91f4d605c97162aeafa3195c7535b571ea56a2a8813af366d054d1f1516428f74')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
