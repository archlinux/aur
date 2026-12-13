# Maintainer: Adityarup Laha <me@adityaruplaha.me>

_pkgname=Chromatograms
_pkgver=1.4.1
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Infrastructure for Chromatographic Mass Spectrometry Data"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('Artistic-2.0')
depends=(
  r-biocparallel
  r-data.table
  r-ggplot2
  r-mscoreutils
  r-protgenerics
  r-s4vectors
  r-spectra
)
optdepends=(
  r-biocstyle
  r-ggiraph
  r-iranges
  r-knitr
  r-msbackendmetabolights
  r-msdatahub
  r-mzr
  r-pheatmap
  r-rcolorbrewer
  r-rmarkdown
  r-roxygen2
  r-testthat
  r-vdiffr
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('3d6b50dd5935f6a0ca09ac7f4b3a862e')
b2sums=('6c7aee530d2c080cafc879288105c3293dccedcad793294a93c472d23a1ac3966f3c0adda5af33869614897a6a4c2b395cd2a5e4e28736dd1633a739ed92c492')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
