# Maintainer: Adam Schadler <ajschadler@gmail.com>

_cranname=paran
_cranver=1.5.6
pkgname=r-${_cranname,,}
pkgver=${_cranver//[:-]/.}
pkgrel=1
pkgdesc="Implementation of Horns technique for evaluating components retained in PCA or FA."
arch=('any')
url="https://cran.r-project.org/package=${_cranname}"
license=("GPL-2.0-only")
depends=(
    "r"
    "r-rlang"
)
source=("https://cran.r-project.org/src/contrib/${_cranname}_${_cranver}.tar.gz")
b2sums=('346fdec4a582da0d92aa60455db9d3c6f9de7bd2089e50d4c08b9e9310f18bb7a8163d3a2b3d0d8ed549fa15886386784e61e5ae9f44a07c980efea33e9f73b4')

build() {
    R CMD INSTALL "${_cranname}_${_cranver}.tar.gz" -l "${srcdir}"
}

#check () {
#    R CMD check --no-manual -l "${srcdir}" "${_cranname}_${_cranver}.tar.gz"
#}

package() {
    install -dm0755 "${pkgdir}/usr/lib/R/library"

    cp -a --no-preserve=ownership "${_cranname}" "${pkgdir}/usr/lib/R/library"
}
