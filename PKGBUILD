# Maintainer: Adam Schadler <ajschadler@gmail.com>

_cranname=phia
_cranver=0.3-2
pkgname=r-${_cranname,,}
pkgver=${_cranver//[:-]/.}
pkgrel=1
pkgdesc="Analysis of model terms based on multiple comparisons of factor contrasts."
arch=("any")
url="https://cran.r-project.org/package=${_cranname}"
license=("GPL-3.0-or-later")
depends=("r" "r-car")
optdepends=("r-lme4")
checkdepends=("${optdepends[@]}")
source=("https://cran.r-project.org/src/contrib/${_cranname}_${_cranver}.tar.gz")
b2sums=('e9345ced33d7e4430e45e32015cd5ddc4f3a569e117f1459773f11ceb116a9169dd26835bf5be22a585176e1f2b5d36e122c63801386b29cc129fbc0f9e46c80')

build() {
    R CMD INSTALL "${_cranname}_${_cranver}.tar.gz" -l "${srcdir}"
}

# Testing requires optional packages...
check () {
    R CMD check --no-vignettes --no-manual -l "${srcdir}" "${_cranname}_${_cranver}.tar.gz"
}

package() {
    install -dm0755 "${pkgdir}/usr/lib/R/library"

    cp -a --no-preserve=ownership "${_cranname}" "${pkgdir}/usr/lib/R/library"
}
