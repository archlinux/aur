# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>

_pkgname=txdbmaker
_pkgver=1.10.2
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
md5sums=('673e05884c826db960fac6653137d02a')
b2sums=('43709de94d8d4a28031839805138e924fdc70f2bd7d31088ddfca988b0bc9702b028845696d852df4a73da8a15e15b4f54fcf80315b655c3eec005710551e0c8')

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
