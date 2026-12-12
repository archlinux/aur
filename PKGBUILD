# Maintainer: Adityarup Laha <me@adityaruplaha.me>

_pkgname=legendry
_pkgver=0.3.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Extended Legends and Axes for 'ggplot2'"
arch=(any)
url="https://cran.r-project.org/package=$_pkgname"
license=('MIT')
depends=(
  r-cli
  r-ggplot2
  r-gtable
  r-lifecycle
  r-rlang
  r-s7
  r-scales
  r-vctrs
)
optdepends=(
  r-knitr
  r-ragg
  r-rmarkdown
  r-svglite
  r-testthat
  r-vdiffr
  r-withr
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('8a44301b030791b317e8ecf7b11dd10a')
b2sums=('ee4eb3b579c7e3ff3865f02e26504177b9e4488981958d5597cc714c039347f78df72d7f6f3b4257aa50fc158ab6f81336df8e3f2b0799ab68881f7d987d74dc')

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
