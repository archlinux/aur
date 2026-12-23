# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=OrganismDbi
_pkgver=1.56.2
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Software to enable the smooth interfacing of different database packages"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('Artistic-2.0')
depends=(
  r-annotationdbi
  r-biobase
  r-biocgenerics
  r-biocmanager
  r-dbi
  r-genomicfeatures
  r-genomicranges
  r-graph
  r-iranges
  r-rbgl
  r-s4vectors
  r-seqinfo
)
optdepends=(
  r-annotationhub
  r-biocstyle
  r-bsgenome.hsapiens.ucsc.hg19
  r-fdb.ucsc.trnas
  r-genomeinfodbdata
  r-homo.sapiens
  r-knitr
  r-rattus.norvegicus
  r-rmariadb
  r-rtracklayer
  r-runit
  r-txdbmaker
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('12b6c7c3f36dc99cc73565c296d3eb4f')
b2sums=('036a84c1f008fd9ee45cb2dddd8e5a1b3e982022636d6a9168820462a584d0eb4816266ac364731ddcbef5ecc7960badb6016bf7c58a3328d55a4b6fbecf16c0')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
