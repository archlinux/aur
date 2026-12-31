# Maintainer: Adityarup Laha <me@adityaruplaha.me>
# Maintainer: Adam Schadler <ajschadler@gmail.com>

_pkgname=phia
_pkgver=0.3-2
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=4
pkgdesc="Post-Hoc Interaction Analysis"
arch=(any)
url="https://cran.r-project.org/package=$_pkgname"
license=('GPL-3.0-or-later')
depends=(
  r-car
)
optdepends=(
  r-lme4
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('74f5579b51b2d23d8f8f6cfb82fdbd02')
b2sums=('e9345ced33d7e4430e45e32015cd5ddc4f3a569e117f1459773f11ceb116a9169dd26835bf5be22a585176e1f2b5d36e122c63801386b29cc129fbc0f9e46c80')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
