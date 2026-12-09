# Maintainer: Adityarup Laha <me@adityaruplaha.me>

_pkgname=enrichit
_pkgver=0.2.8
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="'C++' Implementations of Functional Enrichment Analysis"
arch=(x86_64)
url="https://cran.r-project.org/package=$_pkgname"
license=('Artistic-2.0')
depends=(
  r-rcpp
  r-rlang
  r-s4vectors
  r-summarizedexperiment
  r-yulab.utils
)
makedepends=(
  r-rcppeigen
)
optdepends=(
  r-annotationdbi
  r-biasedurn
  r-clusterprofiler
  r-deseq2
  r-dose
  r-fgsea
  r-gson
  r-jsonlite
  r-qvalue
  r-testthat
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('71316e223c79033a5b40a09dd9646ddc')
b2sums=('584c52bffd4f34f38b432a25f916a57e257fcd7bb7c196a32f74b0b3af83137429aa46ed2b6d49ec595d92043aa8cec2c4e11e0ce3d42af98b8512c1f4b395d7')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
