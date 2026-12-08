# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=R2jags
_pkgver=0.9-0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Using R to Run 'JAGS'"
arch=(any)
url="https://cran.r-project.org/package=$_pkgname"
license=('GPL-3.0-or-later')
depends=(
  r-abind
  r-coda
  r-rjags
  r-stringr
)
optdepends=(
  r-testthat
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('72b16a83ceb0c4123448ee229861bf5b')
b2sums=('076bf3f1884ab80ee78bc79518cab688a1200f167cc6a8c81fbbbf400148218b18182d628ec951e26155256feb1a7e667729353d282c540aa4f3e54e21f6e527')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
