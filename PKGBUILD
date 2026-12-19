# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=svMisc
_pkgver=1.6.1
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="'SciViews::R' - Miscellaneous Functions"
arch=(any)
url="https://cran.r-project.org/package=$_pkgname"
license=('GPL-2.0-only')
depends=(
  r-cli
  r-lifecycle
  r-rlang
)
optdepends=(
  r-covr
  r-knitr
  r-rmarkdown
  r-spelling
  r-testthat
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('e51723fe574a649937bbada321ca7204')
b2sums=('3e27fc4f99fcb32315ea050ef967fe011986874b83c5332561e1e1e70f4dd88ea927b16a88f81ddb433294df4ed918acb24a94d15689a1124c0d112b39a2da84')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
