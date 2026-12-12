# Maintainer: Adityarup Laha <me@adityaruplaha.me>

_pkgname=mev
_pkgver=2.2
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Modelling of Extreme Values"
arch=(x86_64)
url="https://cran.r-project.org/package=$_pkgname"
license=('GPL-3.0-only')
depends=(
  blas
  lapack
  r-alabama
  r-nleqslv
  r-numderiv
  r-rcpp
  r-rsolnp
)
makedepends=(
  r-rcpparmadillo
)
optdepends=(
  r-cobs
  r-evd
  r-expint
  r-gmm
  r-ismev
  r-knitr
  r-mvpot
  r-mvtnorm
  r-revdbayes
  r-rmarkdown
  r-tinytest
  r-truncatednormal
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('1883fe7aeb08c29a8bce72b212b2f8c6')
b2sums=('c0f1a5dc6998628a36d4f4e324902584ac1ad6d47903e8c74e9b0ae571eba6e94c9eb84cd29e56157a1ee18283d1fadf8837daab9e657ef1939e3137c5825592')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
