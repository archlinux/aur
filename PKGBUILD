# Maintainer: Adityarup Laha <me@adityaruplaha.me>

_pkgname=DPQ
_pkgver=0.6-3
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Density, Probability, Quantile ('DPQ') Computations"
arch=(x86_64)
url="https://cran.r-project.org/package=$_pkgname"
license=('GPL-2.0-or-later AND GPL-3.0-only')
depends=(
  r-sfsmisc
)
makedepends=(
  gcc-fortran
)
optdepends=(
  r-cobs
  r-dpqmpfr
  r-gmp
  r-interp
  r-rmpfr
  r-scatterplot3d
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('1cb129a0688d0c4224b5e3a54e966815')
b2sums=('5b285b4e8ae87403badeb6b0012f26c13cb8bc1c56ca739e34b3d238c7ad357060cd1d573f4fd964bfa7cd84e78ea3f077bb4650d43759b3fe3e27691808ae38')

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
