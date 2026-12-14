# Maintainer: Adityarup Laha <me@adityaruplaha.me>

_pkgname=gridpattern
_pkgver=1.6.1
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
md5sums=('0cc51a516065f650d8b7dc63e6125f7a')
b2sums=('4a91af2c78f97f36edf73ff7ebb6291dfb1ffda4e4594e9c0fae3b2996483d9f5d42f83f2dec085f50570fbabce756a5afe1e1bab1b014c847ea7b7ba5cd9335')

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
