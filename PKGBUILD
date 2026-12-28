# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=rTensor
_pkgver=1.5.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Tools for Tensor Analysis and Decomposition"
arch=(any)
url="https://cran.r-project.org/package=$_pkgname"
license=('MIT')
depends=(
  r
)
optdepends=(
  r-testthat
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('f8b188c925cbce0df437fea2cb72ca13')
b2sums=('8b212a1ca41273e724ad20797d7e7291859d5f56338b92421b3fffe6b06db73c85cbaf625bf55f15ccff3bc38ae7bbff73d70868a4f502fab20d744937670b32')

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
