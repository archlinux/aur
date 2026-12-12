# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=phantasus
_pkgver=1.34.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Visual and interactive gene expression analysis"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('MIT')
depends=(
  r-annotationdbi
  r-apeglm
  r-assertthat
  r-biobase
  r-ccapp
  r-config
  r-curl
  r-data.table
  r-deseq2
  r-edger
  r-fgsea
  r-fs
  r-geoquery
  r-ggplot2
  r-gtable
  r-htmltools
  r-httpuv
  r-httr
  r-jsonlite
  r-limma
  r-opencpu
  r-phantasuslite
  r-pheatmap
  r-protolite
  r-rhdf5
  r-rhdf5client
  r-scales
  r-stringr
  r-svglite
  r-xml
  r-yaml
)
optdepends=(
  r-biocstyle
  r-knitr
  r-org.hs.eg.db
  r-org.mm.eg.db
  r-rmarkdown
  r-testthat
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('d06930b92d6566e7be67e7dfd7446686')
b2sums=('72dc75a1f41d1d70b31c3d40c0724a4aaadeaf017681c7c5230e18457a49b7c3d48bfc1d6cfb894334b5247b7519ec9f6af0f393dc202dbbd839f5f98a338f13')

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
