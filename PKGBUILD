# Maintainer: Adityarup Laha <me@adityaruplaha.me>
# Maintainer: Adam Schadler <ajschadler@gmail.com>

_pkgname=paran
_pkgver=1.5.6
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=4
pkgdesc="Horn's Test of Principal Components/Factors"
arch=(any)
url="https://cran.r-project.org/package=$_pkgname"
license=('GPL-2.0-only')
depends=(
  r-rlang
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('635ca8fdb700dd47abd9323707da56e6')
b2sums=('346fdec4a582da0d92aa60455db9d3c6f9de7bd2089e50d4c08b9e9310f18bb7a8163d3a2b3d0d8ed549fa15886386784e61e5ae9f44a07c980efea33e9f73b4')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
