# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>

_pkgname=shinymeta
_pkgver=0.2.2
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Export Domain Logic from Shiny using Meta-Programming"
arch=(any)
url="https://cran.r-project.org/package=$_pkgname"
license=('MIT')
depends=(
  r-callr
  r-fastmap
  r-fs
  r-htmltools
  r-rlang
  r-shiny
  r-sourcetools
  r-styler
)
checkdepends=(
  r-knitr
  r-rmarkdown
  r-stringr
  r-testthat
)
optdepends=(
  r-clipr
  r-cranlogs
  r-dplyr
  r-ggplot2
  r-knitr
  r-magrittr
  r-rmarkdown
  r-shinyace
  r-stringr
  r-testthat
  r-xfun
  r-zoo
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('b4e3731a5cc4371e2e0dd81018ed6409')
b2sums=('cd17196ae9f3d987cc14e6b7eb5a37adc9e172c2119a5f244bfbba48d9804e453feaca74393dd85695e0d807058b5d390c7c8613a6b82686e3203511afc6e153')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

check() {
  cd "$_pkgname/tests"
  R_LIBS="$srcdir/build" NOT_CRAN=true Rscript --vanilla testthat.R
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"

  install -d "$pkgdir/usr/share/licenses/$pkgname"
  ln -s "/usr/lib/R/library/$_pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname"
}
