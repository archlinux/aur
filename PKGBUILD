# Maintainer: Adityarup Laha <me@adityaruplaha.me>

_pkgname=MultipleAlignment
_pkgver=1.0.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Representation of multiple sequence alignments in Bioconductor"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('Artistic-2.0')
depends=(
  r-biocgenerics
  r-biostrings
  r-iranges
  r-s4vectors
  r-seqinfo
)
optdepends=(
  r-biocstyle
  r-knitr
  r-pwalign
  r-rmarkdown
  r-testthat
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('4c9a4bacaf8239605d53de05cdaa544f')
b2sums=('d5d5fd219a2800491271baf5a4832f2daed99a1ad2dd347b9635307cff3d263f4089f63e53dc8f7b6d5c47706019165f9c2797511b179fcc711d7af87cf95a7f')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
