# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>

_pkgname=sccomp
_pkgver=2.6.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=2
pkgdesc="Differential Composition and Variability Analysis for Single-Cell Data"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('GPL-3.0-only')
depends=(
  cmdstan
  r-cli
  r-cmdstanr
  r-crayon
  r-dplyr
  r-fansi
  r-forcats
  r-ggplot2
  r-ggrepel
  r-ggside
  r-glue
  r-instantiate
  r-lifecycle
  r-magrittr
  r-patchwork
  r-posterior
  r-purrr
  r-readr
  r-rlang
  r-scales
  r-singlecellexperiment
  r-stringr
  r-tibble
  r-tidyr
  r-tidyselect
  onetbb
)
makedepends=(
)
checkdepends=(
  r-loo
  r-testthat
  r-tidyseurat
)
optdepends=(
  r-bayesplot
  r-biocstyle
  r-knitr
  r-loo
  r-markdown
  r-prettydoc
  r-remotes
  r-rmarkdown
  r-seuratobject
  r-testthat
  r-tidyseurat
  r-tidysinglecellexperiment
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz"
        "fix-stan-models.patch")
md5sums=('7db4a6a591006660649eb17638ea3f18'
         '6b3fba69d57f420e43f978253c134a9a')
b2sums=('4f0041909af7e05859d390a0f18acd0f47a90343d1c9564e466a3e7181b998dfe198c76e2e468e46d67a7fc3db14b33be193387328a7e04a527117eec212db20'
        '3474eb69e1c2d05e9871a7129e0fb672d4bbef97ff93f9ce97b6912c31b6d1803a3d54ef12a6fc8e40a41929c2e7130abcb70b68511fdff318e3113e46fdbce5')

prepare() {
  # https://github.com/MangiolaLaboratory/sccomp/issues/313
  # https://github.com/MangiolaLaboratory/sccomp/pull/312
  patch -d "$_pkgname" -Np1 < fix-stan-models.patch
}

build() {
  mkdir build
  # compilation needs a lot of memory
  MAKEFLAGS+=" -j1"
  R CMD INSTALL -l build "$_pkgname"
}

check() {
  cd "$_pkgname/tests"
  R_LIBS="$srcdir/build" NOT_CRAN=true Rscript --vanilla testthat.R
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
