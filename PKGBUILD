# Maintainer: Adityarup Laha <me@adityaruplaha.me>

_pkgname=GCPtools
_pkgver=1.4.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=2
pkgdesc="Tools for working with gcloud and gsutil"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('Artistic-2.0')
depends=(
  r-anvilbase
  r-biocbaseutils
  r-dplyr
  r-httr
  r-rlang
  r-tibble
  r-tidyr
)
optdepends=(
  'google-cloud-cli: the gcloud tool'
  r-biocstyle
  r-knitr
  r-rmarkdown
  r-testthat
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('b4fdf3c7fb4829ddbc66f40924058994')
b2sums=('0c9a0e212cf7719c7398d6dd02fa8ebc901f8e2746534c9c7ccc01b58bca6e5e9407cf43dee1c0378c8bbd0ea12712c353005f955a07c8b558f0cf77c898dfee')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
