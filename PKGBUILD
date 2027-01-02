# Maintainer: Adam Schadler <ajschadler@gmail.com>

_cranname=dynlm
_cranver=0.3-6
pkgname=r-${_cranname,,}
pkgver=${_cranver//[:-]/.}
pkgrel=1
pkgdesc="Dynamic linear models and time series regression"
arch=("any")
url="https://cran.r-project.org/package=${_cranname}"
license=("GPL-2.0-only OR GPL-3.0-only")
depends=(
    "r>=2.10.0"
    "r-zoo"
    "r-car>=2.0.0"
    "r-lmtest"
)
makedepends=()
optdepends=(
    "r-sandwich"
    "r-strucchange"
    "r-tsa"
)
checkdepends=("${optdepends[@]}")
source=("https://cran.r-project.org/src/contrib/${_cranname}_${_cranver}.tar.gz")
b2sums=('79d5fb3f67b9cecbae5b097640aeca04b2f0d60233e9035a737d0a0787253aef11a18ae673c0cb53d927a088942861e6e77c93811c2dbae190ca22d6a384c70a')

build() {
    R CMD INSTALL "${_cranname}_${_cranver}.tar.gz" -l "${srcdir}"
}

check() {
    R CMD check --no-vignettes --no-manual -l "${srcdir}" "${_cranname}_${_cranver}.tar.gz"
}

package() {
    install -dm0755 "${pkgdir}/usr/lib/R/library"

    cp -a --no-preserve=ownership "${_cranname}" "${pkgdir}/usr/lib/R/library"
}

# vim: ft=PKGBUILD
