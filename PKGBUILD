# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>

_pkgname=diceR
_pkgver=3.2.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Diverse Cluster Ensemble in R"
arch=(x86_64)
url="https://cran.r-project.org/package=$_pkgname"
license=('MIT')
depends=(
  r-abind
  r-assertthat
  r-clue
  r-clustercrit
  r-clvalid
  r-dplyr
  r-ggplot2
  r-infotheo
  r-klar
  r-magrittr
  r-mclust
  r-pheatmap
  r-purrr
  r-rankaggreg
  r-rcpp
  r-stringr
  r-tidyr
  r-yardstick
)
checkdepends=(
  r-apcluster
  r-dbscan
  r-e1071
  r-kernlab
  r-kohonen
  r-nmf
  r-polca
  r-rtsne
  r-sigclust
  r-testthat
)
optdepends=(
  r-apcluster
  r-covr
  r-dbscan
  r-e1071
  r-kernlab
  r-knitr
  r-kohonen
  r-mixedclust
  r-nmf
  r-pander
  r-polca
  r-progress
  r-rcolorbrewer
  r-rlang
  r-rmarkdown
  r-rtsne
  r-sigclust
  r-testthat
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('ae0b55d1c5d98779cd22d85b187ff465')
b2sums=('5be4a6366178b105802ba1b76aad65bf236b0293cb635a6cb7cb1a588da7b06054a417c655ac2b7bcd4cb6304fc00574a9eea606e021f9995a3ef62ef117f7ea')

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
