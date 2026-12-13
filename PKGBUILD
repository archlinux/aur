# Maintainer: Adityarup Laha <me@adityaruplaha.me>

_pkgname=AnVILGCP
_pkgver=1.8.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=2
pkgdesc="The GCP R Client for the AnVIL"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('Artistic-2.0')
depends=(
  r-anvilbase
  r-biocbaseutils
  r-dplyr
  r-gcptools
  r-httr
  r-jsonlite
  r-rlang
  r-tibble
  r-tidyr
)
optdepends=(
  r-anvil
  r-biocstyle
  r-knitr
  r-rmarkdown
  r-testthat
  r-withr
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('33258e6df24b9cf8a5d1c6ba9a456251')
b2sums=('76f7e2fdcebb9c3e1661b4a6bfe1a121ee315deb8206de8d2a02a1358054e86a04599becff4048320b0b777c581eaba9dae087352f492f0504039f98d01e0580')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
