# Maintainer: Adityarup Laha <me@adityaruplaha.me>

_pkgname=grumpy
_pkgver=1.0.0
pkgname=r-${_pkgname,,}
pkgver=${_pkgver//-/.}
pkgrel=1
pkgdesc="Read 'NumPy' '.npy' and '.npz' Files"
arch=(x86_64)
url="https://cran.r-project.org/package=$_pkgname"
license=('MIT')
depends=(
  r
)
optdepends=(
  r-bench
  r-quarto
  r-rarr
  r-reticulate
  r-rmarkdown
  r-testthat
  r-withr
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
md5sums=('40b5389443891ae970c8fb30bcc9a44c')
b2sums=('0e805eaf744923f91446ec2caaa7613bc400199b4708fe128f98c9575c7834cae17a7861286e4140a901050fed8376fa420701e11683e4d06b3c3575670bdb1d')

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
