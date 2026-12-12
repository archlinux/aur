# Maintainer: Adityarup Laha <me@adityaruplaha.me>

_pkgname=mosdef
_pkgver=1.10.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=2
pkgdesc="MOSt frequently used and useful Differential Expression Functions"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('MIT')
depends=(
  r-annotationdbi
  r-clusterprofiler
  r-deseq2
  r-dt
  r-ggforce
  r-ggplot2
  r-ggrepel
  r-go.db
  r-goseq
  r-htmltools
  r-rcolorbrewer
  r-rlang
  r-s4vectors
  r-scales
  r-summarizedexperiment
  r-topgo
)
optdepends=(
  r-biocstyle
  r-genetonic
  r-knitr
  r-macrophage
  r-org.hs.eg.db
  r-rmarkdown
  r-testthat
  r-txdb.hsapiens.ucsc.hg38.knowngene
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('5b9430cb266ec9b164acc8d57faaecb3')
b2sums=('77fbd87056110d56275b7851fdd4285e777b24baa74f892083833f8c9f4c8cefbd4dfe121bb0c370574b168390d3360b096bd39e92d4003097bbfcad01f8a0aa')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"

  install -d "$pkgdir/usr/share/licenses/$pkgname"
  ln -s "/usr/lib/R/library/$_pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname"
}
