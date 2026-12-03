# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>

_pkgname=paletteer
_pkgver=1.7.1
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Comprehensive Collection of Color Palettes"
arch=(any)
url="https://cran.r-project.org/package=$_pkgname"
license=('GPL-3.0-only')
depends=(
  r-cli
  r-prismatic
  r-rematch2
  r-rlang
  r-rstudioapi
)
checkdepends=(
  r-ggplot2
  r-ggthemes
  r-harrypotter
  r-oompabase
  r-palr
  r-pals
  r-scico
  r-testthat
  r-vdiffr
  r-viridislite
)
optdepends=(
  r-covr
  r-ggplot2
  r-ggthemes
  r-harrypotter
  r-knitr
  r-oompabase
  r-palr
  r-pals
  r-rmarkdown
  r-scico
  r-testthat
  r-vdiffr
  r-viridislite
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('b49cd9e689742394399e33bb363ceaae')
b2sums=('2f93d16fdc88a938288d1f43faee3c53862104f8c5f4c74f0af39a448e6267c7e4b4334a1fd1958f237fa7c26d1ae9efd9b97e6e52feaea877d087d7586ab563')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

check() {
  cd "$_pkgname/tests"
  # Honor upstream's skip_on_ci() for the visual snapshot test file.
  R_LIBS="$srcdir/build" CI=true NOT_CRAN=true Rscript --vanilla testthat.R
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
