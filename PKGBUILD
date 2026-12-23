# Maintainer: Adityarup Laha <me@adityaruplaha.me>

_pkgname=ggpattern
_pkgver=1.4.1
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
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
  r-ggridges
  r-hexbin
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
  r-withr
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('5553cbe569fa6da1698898b6465c2636')
b2sums=('1077e02b3a35c6eaace9a53b655f8b0cee67184ada8c575cfeea287e7b24e08c255975dbfc3a6ec22defc985cc912cf99ce09a9a82035d5d9201c50e3884444e')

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
