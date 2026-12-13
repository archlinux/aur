# Maintainer: sukanka <su975853527@gmail.com>

_pkgname=tsDyn
_pkgver=11.0.6
pkgname=r-${_pkgname,,}
pkgver=11.0.6
pkgrel=1
pkgdesc='Nonlinear Time Series Models with Regime Switching'
arch=('x86_64')
url="https://cran.r-project.org/package=${_pkgname}"
license=('GPL')
depends=(
  r
  r-foreach
  r-forecast
  r-mnormt
  r-tseries
  r-tserieschaos
  r-urca
  r-vars
)
optdepends=(
  r-rgl
  r-rugarch
  r-scatterplot3d
  r-sm
  r-tidyverse
)
source=("https://cran.r-project.org/src/contrib/Archive/${_pkgname}/${_pkgname}_${_pkgver}.tar.gz")
sha256sums=('5ae8676077e0f2ff7a1c24de3c7394330dae9f21bfd6666dbd77bc51928eb9f4')

build() {
  R CMD INSTALL ${_pkgname}_${_pkgver}.tar.gz -l "${srcdir}"
}

package() {
  install -dm0755 "${pkgdir}/usr/lib/R/library"
  cp -a --no-preserve=ownership "${_pkgname}" "${pkgdir}/usr/lib/R/library"
}
# vim:set ts=2 sw=2 et:
