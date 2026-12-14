# Maintainer: Adityarup Laha <me@adityaruplaha.me>

_pkgname=MSstatsBig
_pkgver=1.12.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=2
pkgdesc="MSstats Preprocessing for Larger than Memory Data"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('Artistic-2.0')
depends=(
  r-arrow
  r-data.table
  r-dbi
  r-dplyr
  r-msstats
  r-msstatsconvert
  r-readr
  r-sparklyr
)
optdepends=(
  r-knitr
  r-mockery
  r-rmarkdown
  r-testthat
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('ef1829f08a487c9a1892e7a2fa98421d')
b2sums=('c3d58406e0508f0df0c5481c7a6de1b20874dc5247da56ddc9a7b90118e0a3e50ab34abcf21d849a536d91989e7a41abce20434433572e6570ba566387c7476c')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
