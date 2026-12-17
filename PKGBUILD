# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=tweedie
_pkgver=3.3.2
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Evaluation of Tweedie Exponential Family Models"
arch=(x86_64)
url="https://cran.r-project.org/package=$_pkgname"
license=('GPL-2.0-or-later')
depends=(
  r-lifecycle
  r-statmod
)
makedepends=(
  gcc-fortran
)
optdepends=(
  r-glm2
  r-knitr
  r-rmarkdown
  r-testthat
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('7280831d5146869aa44a0b9fd8c37b94')
b2sums=('47ebe769b4ec33950ab9ea1a6f2250dbfe7ac42cdc0d2a13d040b546be9e3b2a60a9c9bff02519dd6708293f853506eb813f4d8eda45688bbfbd922fd4fcbf8a')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
