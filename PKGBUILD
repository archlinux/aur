# Maintainer: Adam Schadler <ajschadler@gmail.com>

_cranname=multiwayvcov
_cranver=1.2.3
pkgname=r-${_cranname,,}
pkgver=${_cranver//[:-]/.}
pkgrel=1
pkgdesc="Multi-Way Standard Error Clustering"
arch=("any")
url="https://cran.r-project.org/package=${_cranname}"
license=("BSD-2-Clause")
depends=(
    "r>=3.0.0"
    "r-sandwich"
)
makedepends=()
optdepends=("r-lmtest")
checkdepends=("${optdepends[@]}")
source=("https://cran.r-project.org/src/contrib/${_cranname}_${_cranver}.tar.gz")
b2sums=('7ea4a4b6cee960251df93614c073c1afc6a8dad9938bda3bbf00ba78c4fbb0c2c388d86114fd1c4016d022205a013db23417f843199778c782688050ffaf46e8')

build() {
    R CMD INSTALL "${_cranname}_${_cranver}.tar.gz" -l "${srcdir}"
}

check() {
    R CMD check --no-vignettes --no-manual -l "${srcdir}" "${_cranname}_${_cranver}.tar.gz"
}

package() {
    install -dm0755 "${pkgdir}/usr/lib/R/library"

    cp -a --no-preserve=ownership "${_cranname}" "${pkgdir}/usr/lib/R/library"
    install -Dm644 "${_cranname}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}

# vim: ft=PKGBUILD
