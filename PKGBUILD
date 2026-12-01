# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>

_pkgname=goSorensen
_pkgver=1.16.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Statistical inference based on the Sorensen-Dice dissimilarity and the Gene Ontology (GO)"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('GPL-3.0-only')
depends=(
  r-clusterprofiler
  r-goprofiles
  r-stringr
  r-withr
)

optdepends=(
  r-annotationdbi
  r-biocmanager
  r-biocstyle
  r-dt
  r-ggplot2
  r-ggrepel
  r-go.db
  r-knitr
  r-magick
  r-org.ag.eg.db
  r-org.at.tair.db
  r-org.bt.eg.db
  r-org.ce.eg.db
  r-org.cf.eg.db
  r-org.dm.eg.db
  r-org.dr.eg.db
  r-org.eck12.eg.db
  r-org.ecsakai.eg.db
  r-org.gg.eg.db
  r-org.hs.eg.db
  r-org.mm.eg.db
  r-org.mmu.eg.db
  r-org.pt.eg.db
  r-org.rn.eg.db
  r-org.sc.sgd.db
  r-org.ss.eg.db
  r-org.xl.eg.db
  r-rmarkdown
)
source=("https://bioconductor.org/packages/release/bioc/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('6e6b26cf5272c630fc96883f051d6fd6')
b2sums=('69a20a5e7bcaef85b8613d4fb7eb35f14a76274e90c1d1868bd23b863fbd8cb6106eb0a861e7abdbf3212038a4d466e07ba86e94e29ec50d8f905f8fb130d304')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
