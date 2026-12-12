# Maintainer: Adityarup Laha <me@adityaruplaha.me>

_pkgname=JavaGD
_pkgver=0.6-6
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=2
pkgdesc="Java Graphics Device"
arch=(x86_64)
url="https://cran.r-project.org/package=$_pkgname"
license=('GPL-2.0-only OR GPL-3.0-only')
depends=(
  r-rjava
)
makedepends=(
  java-environment
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('4582fb7f29dd5fafb06bbeaab8da4ade')
b2sums=('33d40af1fd9f4c4b442906c7e37078e9d7d6e7199393389be49d51fdd8c39ba02c83ea1562358b79aa0c7a24b052709cc1f0ae6f3cf2146dc3e07f137f6c643e')

build() {
  export JAVA_HOME=/usr/lib/jvm/default
  export JAVA=$JAVA_HOME/bin/java
  export JAVA_CPPFLAGS="-I$JAVA_HOME/include -I$JAVA_HOME/include/linux"
  export JAVA_LIBS="-L$JAVA_HOME/lib/server -ljvm"

  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
