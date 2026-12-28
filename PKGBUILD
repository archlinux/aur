# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=tcltk2
_pkgver=1.6.1
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Tcl/Tk Additions"
arch=(any)
url="https://cran.r-project.org/package=$_pkgname"
license=('LGPL-3.0-only AND LicenseRef-tcltk2')
depends=(
  r
  tk
)
optdepends=(
  r-covr
  r-knitr
  r-rmarkdown
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('23e4cdc6c229a799c75e3684f2db6954')
b2sums=('c516781bcb7a38905cf08088cb924a389b1613a18fcee686e704a8efb1e6af27f797728ba0afacc0aba95d7e80092e51f363fde3e0dd4f2c7178a5d546c1bb7b')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"

  install -Dm644 "$_pkgname/LICENSE.note" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
