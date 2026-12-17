# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>

_pkgname=detectseparation
_pkgver=0.5.0
pkgname=r-${_pkgname,,}
pkgver=0.5.0
pkgrel=1
pkgdesc='Detect and Check for Separation and Infinite Maximum Likelihood Estimates'
arch=('any')
url="https://cran.r-project.org/package=${_pkgname}"
license=('GPL')
depends=(
  r
  r-lpsolveapi
  r-pkgload
  r-roi
  r-roi.plugin.lpsolve
)
optdepends=(
  r-aer
  r-brglm2
  r-covr
  r-knitr
  r-rmarkdown
  r-roi.plugin.alabama
  r-roi.plugin.ecos
  r-roi.plugin.glpk
  r-roi.plugin.neos
  r-tinytest
)
source=("https://cran.r-project.org/src/contrib/${_pkgname}_${_pkgver}.tar.gz")
sha256sums=('aaa08c308968ab7762a59075a7669b46c162c04d2ec9215670c4125342322fc9')

build() {
  R CMD INSTALL ${_pkgname}_${_pkgver}.tar.gz -l "${srcdir}"
}

package() {
  install -dm0755 "${pkgdir}/usr/lib/R/library"
  cp -a --no-preserve=ownership "${_pkgname}" "${pkgdir}/usr/lib/R/library"
}
# vim:set ts=2 sw=2 et:
