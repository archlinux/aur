# Maintainer: Adityarup Laha <me@adityaruplaha.me>

_pkgname=MsBackendParquet
_pkgver=1.0.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Apache Parquet-based Mass Spectrometry Data Backend"
arch=(x86_64)
url="https://bioconductor.org/packages/$_pkgname"
license=('Artistic-2.0')
depends=(
  r-arrow
  r-biocparallel
  r-dbi
  r-duckdb
  r-iranges
  r-jsonlite
  r-mscoreutils
  r-progress
  r-protgenerics
  r-s4vectors
  r-spectra
)
optdepends=(
  r-bench
  r-biocstyle
  r-dplyr
  r-knitr
  r-msdatahub
  r-msexperiment
  r-mzr
  r-rmarkdown
  r-spectraql
  r-testthat
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('37b4addf4033d8335c9cd5420ade1734')
b2sums=('d8f337a10d2f841365e9e38d8bfabe1e1bcd8bcf7cbf79f63683c7df6227342369ce1ba085eafba61b0320edad3f591ed335674801d6d07c3c1c5562ba8624cb')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
