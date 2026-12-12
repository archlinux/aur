# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>

_pkgname=Rarr
_pkgver=2.2.2
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="A Simple and Performant Native R Reader & Writer for Zarr Arrays"
arch=(x86_64)
url="https://bioconductor.org/packages/$_pkgname"
license=('MIT')
depends=(
  r-curl
  r-grumpy
  r-jsonlite
  r-paws.storage
  r-r.utils
  r-rlang
  blosc
  zstd
)
checkdepends=(
  r-testthat
  r-withr
)
optdepends=(
  r-biocstyle
  r-knitr
  r-progressr
  r-rmarkdown
  r-testthat
  r-withr
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('3b64cee2b4250a8b42096ceabbdbfc06')
b2sums=('9fc0d0880c58e6bccc970a15121481804f4e21fabce1253140bb4c0f267a15c8822b4824b5cc826d2f2f4a1d8f203ee2ef8a58d1c44aa1da48e53fd374209e21')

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

  install -d "$pkgdir/usr/share/licenses/$pkgname"
  ln -s "/usr/lib/R/library/$_pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname"
}
