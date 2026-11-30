# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=ggtree
_pkgver=4.4.0
pkgname=r-${_pkgname,,}
pkgver=4.4.0
pkgrel=1
pkgdesc='an R package for visualization of tree and annotation data'
arch=('any')
url="https://bioconductor.org/packages/${_pkgname}"
license=('Artistic2.0')
depends=(
  r
  r-ape
  r-aplot
  r-cli
  r-dplyr
  r-ggfun
  r-ggiraph
  r-ggplot2
  r-magrittr
  r-purrr
  r-rlang
  r-scales
  r-tidyr
  r-tidytree
  r-treeio
  r-treelayout
  r-yulab.utils
)
optdepends=(
  r-biostrings
  r-emojifont
  r-ggimage
  r-ggplotify
  r-glue
  r-igraph
  r-knitr
  r-prettydoc
  r-rmarkdown
  r-shadowtext
  r-testthat
  r-tibble
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
sha256sums=('49ddec2a74ec7dffbf4c9450703ef24c5518166e8ed4d991f45dcccafb221944')

build() {
  R CMD INSTALL ${_pkgname}_${_pkgver}.tar.gz -l "${srcdir}"
}

package() {
  install -dm0755 "${pkgdir}/usr/lib/R/library"
  cp -a --no-preserve=ownership "${_pkgname}" "${pkgdir}/usr/lib/R/library"
}
# vim:set ts=2 sw=2 et:
