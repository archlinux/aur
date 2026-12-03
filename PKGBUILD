# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=MSnbase
_pkgver=2.40.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Base Functions and Classes for Mass Spectrometry and Proteomics"
arch=(x86_64)
url="https://bioconductor.org/packages/$_pkgname"
license=('Artistic-2.0')
depends=(
  r-affy
  r-biobase
  r-biocgenerics
  r-biocparallel
  r-digest
  r-ggplot2
  r-impute
  r-iranges
  r-maldiquant
  r-mscoreutils
  r-mzid
  r-mzr
  r-pcamethods
  r-plyr
  r-protgenerics
  r-psmatch
  r-ptmods
  r-rcpp
  r-s4vectors
  r-scales
  r-vsn
)
optdepends=(
  r-annotationhub
  r-biocstyle
  r-gplots
  r-gridextra
  r-imputelcmd
  r-knitr
  r-magick
  r-magrittr
  r-microbenchmark
  r-msdatahub
  r-norm
  r-proloc
  r-prolocdata
  r-rdisop
  r-rgl
  r-rmarkdown
  r-roxygen2
  r-rpx
  r-shiny
  r-spectra
  r-summarizedexperiment
  r-testthat
  r-xml
  r-zoo
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('f26b8b3adca45c65d5e40283ef1ca966')
b2sums=('6c48f3784a8f62a97051fb1f72e33dcd7aea5cabebdaaefa8f8194c24e006dc85ea21240d82f0edffd9375e0a53d5bd4f4a00eb320fb3bc3f1df1c23f6683b99')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
