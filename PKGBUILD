# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=corrgram
_pkgver=1.16
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Plot a Correlogram"
arch=(any)
url="https://cran.r-project.org/package=$_pkgname"
license=('MIT')
depends=(
  r-ellipse
)
optdepends=(
  r-gridbase
  r-hexbin
  r-knitr
  r-psych
  r-rmarkdown
  r-seriation
  r-sfsmisc
  r-testthat
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('111f6294ba95d36a4bbba59eaca39b1e')
b2sums=('15242edb3b1c6fced2bd432068f4cfe7866925acf45f6a6d8f8ffe984f3e8a612d85e3d049145455d609f2605818c5e9e26491f74653afc1442d933df4eb901d')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
