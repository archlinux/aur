# Maintainer: Adam Schadler <ajschadler@gmail.com>

_cranname=pcse
_cranver=1.9.1.1
pkgname=r-${_cranname,,}
pkgver=${_cranver//[:-]/.}
pkgrel=1
pkgdesc="A function to estimate panel-corrected standard errors"
arch=("any")
url="https://cran.r-project.org/package=${_cranname}"
license=("GPL-3.0-or-later")
depends=("r")
makedepends=()
optdepends=()
source=("https://cran.r-project.org/src/contrib/${_cranname}_${_cranver}.tar.gz")
b2sums=('7269864be6b3e1f74c9c1c13ff1a6dc6ef20724a4850277d73acfe1e67e524b4cb84b21e08199a51fb3dd38f9a0ef1586391131e2e863d2f9ff72a1cd713e2fc')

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
