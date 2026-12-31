# Maintainer: Adityarup Laha <me@adityaruplaha.me>
# Maintainer: Adam Schadler <ajschadler@gmail.com>

_pkgname=future.callr
_pkgver=1.0.2
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=3
pkgdesc="Parallel Future Backend using 'callr'"
arch=(any)
url="https://cran.r-project.org/package=$_pkgname"
license=('Apache')
depends=(
  r-callr
  r-future
  r-parallelly
)
checkdepends=(
  r-future.apply
  r-listenv
)
optdepends=(
  r-future.apply
  r-listenv
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('647fc3b3b6626a8c51ae95af903128aa')
b2sums=('d4d656c661fb913016b45440b7189ea4b900d8b7fdda40c9bafc321ccec3a7dfd7580145beb414cf8a7adf16aa53aef610d6d3df7a290f44e70c4abd5876aa1a')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

check() {
  cd "$_pkgname/tests"
  for i in *.R; do
    R_LIBS="$srcdir/build" Rscript --vanilla "$i"
  done
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
