# Maintainer: sukanka <su975853527@gmail.com>

_pkgname=CVXR
_pkgver=1.9.4
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Disciplined Convex Optimization"
arch=(x86_64)
url="https://cran.r-project.org/package=$_pkgname"
license=('Apache-2.0')
depends=(
  r-clarabel
  r-cli
  r-gmp
  r-highs
  r-osqp
  r-rcpp
  r-s7
  r-scs
  r-slam
)
makedepends=(
  r-rcppeigen
)
optdepends=(
  r-jsonlite
  r-knitr
  r-rlang
  r-rmarkdown
  r-testthat
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('287161ab9da8a5f9dead00b7fa3145ea')
b2sums=('c68f0f553ee5b5d0c75c66da1e045d264c4d2668b081bddf567ed90cf78e094982922a958d44256e3b4adf9563b41f1f3d3e28a9c3c09c087c1c885de08c0462')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
