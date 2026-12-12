# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>

_pkgname=statsExpressions
_pkgver=2.2.2
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Tidy Dataframes and Expressions with Statistical Details"
arch=(any)
url="https://cran.r-project.org/package=$_pkgname"
license=('MIT')
depends=(
  r-afex
  r-bayesfactor
  r-bayestestr
  r-correlation
  r-datawizard
  r-dplyr
  r-effectsize
  r-glue
  r-insight
  r-parameters
  r-performance
  r-pmcmrplus
  r-purrr
  r-rlang
  r-rstantools
  r-tidyr
  r-withr
  r-wrs2
)
optdepends=(
  r-ggplot2
  r-knitr
  r-metabma
  r-metafor
  r-metaplus
  r-patrick
  r-rmarkdown
  r-testthat
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('9a1d9c7d67b702bc9c0162e01a8822d9')
b2sums=('6062f24a4eff064162a9c60a27cb95312564b127cd57536fe201f6f0b3359fa33bef84014c1bf7703d7f2fe8139d4b38c1e2ce6d66a32ecbc5cd1a5f26fcaf27')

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
