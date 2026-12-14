# Maintainer: Adityarup Laha <me@adityaruplaha.me>

_pkgname=ggpattern
_pkgver=1.3.1
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=2
pkgdesc="'ggplot2' Pattern Geoms"
arch=(any)
url="https://cran.r-project.org/package=$_pkgname"
license=('MIT')
depends=(
  r-cli
  r-ggplot2
  r-glue
  r-gridpattern
  r-lifecycle
  r-rlang
  r-scales
  r-vctrs
)
optdepends=(
  r-ambient
  r-dplyr
  r-gganimate
  r-knitr
  r-magick
  r-mapproj
  r-maps
  r-png
  r-ragg
  r-readr
  r-rmarkdown
  r-sf
  r-svglite
  r-testthat
  r-vdiffr
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('d9a5ebdac57744572bf158bdb8d0d188')
b2sums=('6085b9f370ecf8fbe848a246d995f74da5d56e2add056a5c229d63ba37be1c745492c24752694fdbded07caefcc9d2b2e69815c8daeee335122b69af1b872138')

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
