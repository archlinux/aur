# Maintainer: Pekka Ristola <pekkarr [at] protonmail [dot] com>

_pkgname=dartRverse
_pkgver=1.3.1
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Install and Load the 'dartRverse' Suits of Packages"
arch=(any)
url="https://cran.r-project.org/package=$_pkgname"
license=('GPL-3.0-or-later')
depends=(
  r-cli
  r-httr
  r-remotes
  r-rlang
)
optdepends=(
  r-dartr.base
  r-dartr.captive
  r-dartr.data
  r-dartr.popgen
  r-dartr.sexlinked
  r-dartr.sim
  r-dartr.spatial
  r-testthat
  r-withr
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('53623dbe589ee5449e98aedac52dac9e')
b2sums=('39a97c593322df5f9d71389282bed49a270c970e878b33b3096190359ef95990bf01bd53dd49797ef64d4b0505ad0405a8da3e3b127364431272e333f9337b4d')

build() {
  mkdir build
  R CMD INSTALL -l build "$_pkgname"
}

package() {
  install -d "$pkgdir/usr/lib/R/library"
  cp -a --no-preserve=ownership "build/$_pkgname" "$pkgdir/usr/lib/R/library"
}
