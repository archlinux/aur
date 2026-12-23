# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>
# Contributor: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=bigrquery
_pkgver=1.6.3
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="An Interface to Google's 'BigQuery' 'API'"
arch=(x86_64)
url="https://cran.r-project.org/package=$_pkgname"
license=('MIT')
depends=(
  r-bit64
  r-brio
  r-cli
  r-clock
  r-curl
  r-dbi
  r-gargle
  r-httr
  r-jsonlite
  r-lifecycle
  r-prettyunits
  r-rlang
  r-tibble
)
makedepends=(
  r-cpp11
  r-rapidjsonr
)
checkdepends=(
  r-blob
  r-dbplyr
  r-dplyr
  r-testthat
  r-wk
)
optdepends=(
  r-bigrquerystorage
  r-blob
  r-covr
  r-dbplyr
  r-dplyr
  r-hms
  r-nanoparquet
  r-readr
  r-sodium
  r-testthat
  r-withr
  r-wk
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('f6670ec504a62b22c8cb2e6c0beeaf3a')
b2sums=('245b898c9dcff6507b4c75c20398b7b31cb097881cd668eff3590e61b8273cf96ae23616230c290ef3ecf7091d279fc37cd685549725484db745ccbdd0854443')

prepare() {
  # skip tests that need bigrquerystorage
  sed -e '/"check_api respects inputs"/a\  skip("needs bigrquerystorage")' \
      -e '/"explicit api selection is silent"/a\  skip("needs bigrquerystorage")' \
      -i "$_pkgname/tests/testthat/test-bq-download.R"
}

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
