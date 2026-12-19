# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=mhsmm
_pkgver=0.5.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Inference for Hidden Markov and Semi-Markov Models"
arch=(x86_64)
url="https://cran.r-project.org/package=$_pkgname"
license=('GPL-2.0-or-later')
depends=(
  r-mvtnorm
  r-rcpp
)
optdepends=(
  r-tinytest
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('a1986da37d25438970acecae986be0c5')
b2sums=('78bf39a41f8c48151da1310b0a0e00c7872e1d8f0ddab5bb4b5eed011e138754924bc39390fdafc061da68685941668d8be590952dc66abf3b309b7fc77cbfe5')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
