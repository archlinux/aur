# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>

_pkgname=txdbmaker
_pkgver=1.9.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Tools for making TxDb objects from genomic annotations"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('Artistic-2.0')
depends=(
  r-annotationdbi
  r-biobase
  r-biocgenerics
  r-biocio
  r-biomart
  r-dbi
  r-genomeinfodb
  r-genomicfeatures
  r-genomicranges
  r-httr
  r-iranges
  r-rjson
  r-rsqlite
  r-rtracklayer
  r-s4vectors
  r-seqinfo
  r-ucsc.utils
)
checkdepends=(
  r-genomeinfodbdata
  r-rmariadb
  r-runit
)
optdepends=(
  r-biocstyle
  r-ensembldb
  r-genomeinfodbdata
  r-knitr
  r-rmariadb
  r-runit
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('5cd2c8231a561e04d2238faf0eda5d47')
b2sums=('2dbac781458078e24c3f9c3ff73eddc0274e5743b247e2d71ebbfcbc18d87c75ebcf72ab427959a7ced3a2995e7320751d6b1425b9cccbe0b3cf75f9ae187864')

prepare() {
  # These tests download from Ensembl and UCSC, which the build chroot cannot reach
  rm "$_pkgname/inst/unitTests/test_makeTxDbFromBiomart.R"
  rm "$_pkgname/inst/unitTests/test_makeTxDbFromUCSC.R"
}

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

check() {
  cd "$_pkgname/tests"
  R_LIBS="$srcdir/build" Rscript --vanilla run_unitTests.R
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
