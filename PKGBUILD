# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=akima
_pkgver=0.6-3.6
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Interpolation of Irregularly and Regularly Spaced Data"
arch=(x86_64)
url="https://cran.r-project.org/package=$_pkgname"
license=('LicenseRef-scancode-acm-sla')
depends=(
  r-sp
)
makedepends=(
  gcc-fortran
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('fc24e4bbb9b7c27863307a1a760208e6')
b2sums=('f2a9529433fbcc0319f3168be5c590baa3331b9e2a84b901ddf2af087f1c52008a46a872d3252466b60e5faeea16528c8aec8de8afdb214f6f48c894b703392a')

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
