# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>

_pkgname=RAIDS
_pkgver=1.12.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Robust Ancestry Inference using Data Synthesis"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=(Apache)
depends=(
  r-annotationdbi
  r-annotationfilter
  r-biocparallel
  r-bsgenome
  r-bsgenome.hsapiens.ucsc.hg38
  r-dplyr
  r-ensembldb
  r-gdsfmt
  r-genesis
  r-genio
  r-genomicranges
  r-ggplot2
  r-iranges
  r-matrixgenerics
  r-philentropy
  r-proc
  r-rlang
  r-rsamtools
  r-s4vectors
  r-seqinfo
  r-snprelate
  r-stringr
  r-variantannotation
)
checkdepends=(
  r-testthat
)
optdepends=(
  r-biocstyle
  r-ensdb.hsapiens.v86
  r-genomeinfodb
  r-knitr
  r-rmarkdown
  r-testthat
  r-withr
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('dc5c80292a409026b69f53c73a6a5582')
b2sums=('e529078510a4981e1e3b3c0b9cf8190a551d1ea78faa4f80b99e85ef3a382c3450eca9dd9ebad01016834e786bf30091041c90948bfd13004d748c176fa16060')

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
