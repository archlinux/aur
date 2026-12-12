# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=metaseqR2
_pkgver=1.26.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="An R package for the analysis and result reporting of RNA-Seq data by combining multiple statistical algorithms"
arch=(x86_64)
url="https://bioconductor.org/packages/$_pkgname"
license=('GPL-3.0-or-later')
depends=(
  r-absseq
  r-biobase
  r-biocgenerics
  r-biocparallel
  r-biomart
  r-biostrings
  r-corrplot
  r-deseq2
  r-dss
  r-dt
  r-edaseq
  r-edger
  r-genefilter
  r-genomeinfodb
  r-genomicalignments
  r-genomicfeatures
  r-genomicranges
  r-gplots
  r-harmonicmeanp
  r-heatmaply
  r-htmltools
  r-httr
  r-iranges
  r-jsonlite
  r-limma
  r-locfit
  r-log4r
  r-magrittr
  r-nbpseq
  r-pander
  r-qvalue
  r-rmarkdown
  r-rmdformats
  r-rsamtools
  r-rsqlite
  r-rtracklayer
  r-s4vectors
  r-seqinfo
  r-stringr
  r-summarizedexperiment
  r-txdbmaker
  r-venndiagram
  r-vsn
  r-yaml
  r-zoo
)
optdepends=(
  r-biocmanager
  r-biocstyle
  r-bsgenome
  r-knitr
  r-rmysql
  r-runit
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('eefa1309064f8eec22fb6cf708e4351c')
b2sums=('dfe849b845f93da3a5282e98c2f520e50dc97253a910ae2e93975ec61f9dbb0d20fc993b0991be8b047faf3a4c52fc80eb60c2b1c1771d9bdcb8a4cec7e015a5')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
