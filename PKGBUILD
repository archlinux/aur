# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>

_pkgname=lbfgs
_pkgver=1.2.4
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Limited-Memory BFGS Optimization"
arch=(x86_64)
url="https://cran.r-project.org/package=$_pkgname"
license=('GPL-2.0-or-later')
depends=(
  r-rcpp
)
optdepends=(
  r-glmnet
  r-inline
  r-knitr
  r-microbenchmark
  r-rcpparmadillo
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('d2192bec4dbc65885fed4ad6001371f5')
b2sums=('f546c57c9b3592742932b7f24c531e47da376aa290f6b078e563665447da758fd27954a9a55a18aba98a61cd257ef2b6037b3f9ff419b6875696493b5eedd0cd')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
