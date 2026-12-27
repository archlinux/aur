# Maintainer: Adityarup Laha <me@adityaruplaha.me>

_pkgname=muSpaData
_pkgver=1.6.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=2
pkgdesc="Multi-sample multi-group spatially resolved transcriptomic data"
arch=(any)
url="https://bioconductor.org/packages/$_pkgname"
license=('MIT')
depends=(
  r-experimenthub
)
optdepends=(
  r-biocstyle
  r-ggplot2
  r-knitr
  r-r.utils
  r-rmarkdown
  r-spatialexperiment
)
source=("https://bioconductor.org/packages/release/data/experiment/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('56feb4cbb62edd0e76cef260cf90957f')
b2sums=('fbb876856a69698df17402aa7e8d53a6bcfd02e4e3a5bbbaf1c3911d14e5e013f4c2c317771b45b416f640cfec25273c00347f80b8920131a90bbb991707e6fc')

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
