# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>

_pkgname=terraTCGAdata
_pkgver=1.18.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="OpenAccess TCGA Data on Terra as MultiAssayExperiment"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('Artistic-2.0')
depends=(
  r-anvil
  r-anvilgcp
  r-biocfilecache
  r-dplyr
  r-genomicranges
  r-multiassayexperiment
  r-raggedexperiment
  r-readr
  r-s4vectors
  r-tcgautils
  r-tidyr
)
checkdepends=(
  r-testthat
)
optdepends=(
  r-anvilbase
  r-biocstyle
  r-gcptools
  r-knitr
  r-rmarkdown
  r-testthat
  r-withr
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('cc94feed5ced012320c456a19d6b4c90')
b2sums=('d4ec1553d7a33dc58ba45affa7124b4c894f408e3e2b7721c040a26e288c68e42c0cdc8f43261bb64b09556374ebfae82813b07728e08973dedca22308085d81')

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
}
