# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>

_pkgname=spatialLIBD
_pkgver=1.26.4
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="an R/Bioconductor package to visualize spatially-resolved transcriptomics data"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('Artistic-2.0')
depends=(
  r-annotationhub
  r-benchmarkme
  r-biocfilecache
  r-biocgenerics
  r-circlize
  r-cli
  r-complexheatmap
  r-cowplot
  r-dplyr
  r-dt
  r-edger
  r-experimenthub
  r-genomicranges
  r-ggplot2
  r-golem
  r-htmltools
  r-iranges
  r-jsonlite
  r-limma
  r-magick
  r-markdown
  r-matrixgenerics
  r-paletteer
  r-plotly
  r-png
  r-rlang
  r-rtracklayer
  r-s4vectors
  r-scales
  r-scater
  r-scrapper
  r-scuttle
  r-sessioninfo
  r-shiny
  r-shinywidgets
  r-singlecellexperiment
  r-spatialexperiment
  r-statmod
  r-summarizedexperiment
  r-tibble
  r-viridislite
)
checkdepends=(
  r-testthat
)
optdepends=(
  r-biocmanager
  r-biocstyle
  r-covr
  r-delayedarray
  r-dropletutils
  r-here
  r-knitr
  r-lobstr
  r-rcolorbrewer
  r-refmanager
  r-rmarkdown
  r-sf
  r-spatialfeatureexperiment
  r-testthat
  r-xml2
)
source=("https://bioconductor.org/packages/release/data/experiment/src/contrib/${_pkgname}_${_pkgver}.tar.gz"
        "fix-tests.patch")
md5sums=('27555ee0126528d5410e0785734a8a71'
         'ff2fc6d00615921ec62383cabcea1afb')
b2sums=('212a36732d8f5e969509325224977e8b6bd0e07e80f4d69f2b32be584f0e4ae9792bb6085e90751374eac2b9d80bab4fe4487e429119aef07e58d3f226136af8'
        '637e4f2e31c0e77dfefacffd24c5e8a90b3bc70b36d68ec2fffebc41ca0bafe94707f02e67d42f22497d354a36b91157219d795661e80c173361fd33b20ae523')

#prepare() {
  # skip failing tests
#  patch -Np1 -i fix-tests.patch
#}

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

#check() {
#  cd "$_pkgname/tests"
#  R_LIBS="$srcdir/build" NOT_CRAN=true Rscript --vanilla testthat.R
#}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
