# Maintainer: Adam Schadler <ajschadler@gmail.com>

_cranname=future.callr
_cranver=1.0.2
pkgname=r-${_cranname,,}
pkgver=${_cranver//[:-]/.}
pkgrel=1
pkgdesc="Implementation of the Future API on top of the callr package"
arch=('any')
url="https://cran.r-project.org/package=${_cranname}"
license=('LGPL-2.1-or-later')
depends=(
    'r>=3.4.0'
    'r-future>=1.80.0'
    'r-callr>=2.0.3'
)
makedepends=()
optdepends=(
    'r-future.apply'
    'r-listenv'
)
checkdepends=(${optdepends[@]})
source=("https://cran.r-project.org/src/contrib/${_cranname}_${_cranver}.tar.gz")
b2sums=('d4d656c661fb913016b45440b7189ea4b900d8b7fdda40c9bafc321ccec3a7dfd7580145beb414cf8a7adf16aa53aef610d6d3df7a290f44e70c4abd5876aa1a')

build() {
    R CMD INSTALL ${_cranname}_${_cranver}.tar.gz -l "${srcdir}"
}

# Testing requires optional packages.
#check () {
#    R CMD check --no-manual -l "${srcdir}" "${_cranname}_${_cranver}.tar.gz"
#}

package() {
    install -dm0755 "${pkgdir}/usr/lib/R/library"

    cp -a --no-preserve=ownership "${_cranname}" "${pkgdir}/usr/lib/R/library"
}
