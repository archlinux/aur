# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>

_pkgname=BiocHubsShiny
_pkgver=1.14.1
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="View AnnotationHub and ExperimentHub Resources Interactively"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('Artistic-2.0')
depends=(
  r-annotationhub
  r-dt
  r-experimenthub
  r-htmlwidgets
  r-rclipboard
  r-s4vectors
  r-shiny
  r-shinyace
  r-shinybiocloader
  r-shinyjs
  r-shinythemes
)
optdepends=(
  r-biocmanager
  r-biocstyle
  r-curl
  r-glue
  r-knitr
  r-rmarkdown
  r-sessioninfo
  r-shinytest2
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('15b8cc333aef3a15660361a71ea0f316')
b2sums=('0ed5b3215f28811f3baa01cc67caa62458c2160719ab09344a318e2bb6cf484ad024a9b4fa56ce5d56c6a421431af55c4cd89f83638a06103a79021d980c1e3e')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
