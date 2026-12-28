# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=Rsolnp
_pkgver=2.0.1
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="General Non-Linear Optimization"
arch=(x86_64)
url="https://cran.r-project.org/package=$_pkgname"
license=('GPL-2.0-only')
depends=(
  r-future.apply
  r-numderiv
  r-rcpp
  r-truncnorm
)
makedepends=(
  r-rcpparmadillo
)
optdepends=(
  r-knitr
  r-rmarkdown
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('077f7421b25aecc4aec5c5b500786380')
b2sums=('f3007c393e1f15d6b3783206eb7d3d88dc556bd6dfe3f988f1e94f48a7ec7b4ba48c85c143fdb84826babe6730c130f4f1899137ab00b966332346a6c5a597c2')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
