# Maintainer: Adam Schadler <ajschadler@gmail.com>

_cranname=RWiener
_cranver=1.3-3
pkgname=r-${_cranname,,}
pkgver=${_cranver//[:-]/.}
pkgrel=1
pkgdesc="Wiener Process Distribution Functions"
arch=("x86_64")
url="https://cran.r-project.org/package=${_cranname}"
license=("GPL-2.0-or-later")
depends=("r>=3.0.0")
makedepends=()
optdepends=()
source=("https://cran.r-project.org/src/contrib/${_cranname}_${_cranver}.tar.gz")
b2sums=('15aa731a07702339c9adeae00a2d60f4406b8320660e606ac0a313bff7810483265b042be0b890abadbcbd797969148a68c4311201908d22f7a5e1b3d836c4e3')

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
