# Maintainer: Adityarup Laha <me@adityaruplaha.me>

_pkgname=gridpattern
_pkgver=1.6.2
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="'grid' Pattern Grobs"
arch=(any)
url="https://cran.r-project.org/package=$_pkgname"
license=('MIT')
depends=(
  r-glue
  r-memoise
  r-png
  r-rlang
  r-sf
)
optdepends=(
  r-ambient
  r-aqp
  r-artsy
  r-ggplot2
  r-gtable
  r-knitr
  r-magick
  r-ragg
  r-rmarkdown
  r-scales
  r-svglite
  r-testthat
  r-unicode
  r-vdiffr
  r-withr
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('18cb845b3428601aeb70da3015af1202')
b2sums=('1002566620adc576131effd5094dcfb8d49b69b6e9c0fb7d0c81de6d9e97c1ecaf885d39d9fb6f5d2338954133237a317239591d107903094b3b572c581b463b')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"

  install -d "$pkgdir/usr/share/licenses/$pkgname"
  ln -s "/usr/lib/R/library/$_pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname"
}
