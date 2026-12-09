# Maintainer: TheBill2001 <tuantran1632001 at gmail dot com>

_pkgname=hunspell-vi
pkgname="${_pkgname}-git"
pkgver=2.2.0.r42.g39cc647
pkgrel=1
pkgdesc="Vietnamese dictionaries for Hunspell"
arch=('x86_64')
url="https://github.com/1ec5/${_pkgname}.git"
license=('GPL-2.0')
provides=('hunspell-dictionary' "${_pkgname}")
conflicts=("${_pkgname}")
depends=('hunspell')
source=("git+${url}")
sha256sums=('SKIP')

pkgver() {
    cd "${srcdir}/${_pkgname}"
    git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

package() {
    cd "${srcdir}/${_pkgname}/dictionaries"

    install -D -m644 "vi-DauCu.dic" "${pkgdir}/usr/share/hunspell/vi_VN-old.dic"
    install -D -m644 "vi-DauCu.aff" "${pkgdir}/usr/share/hunspell/vi_VN-old.aff"

    install -D -m644 "vi-DauMoi.dic" "${pkgdir}/usr/share/hunspell/vi_VN-new.dic"
    install -D -m644 "vi-DauMoi.aff" "${pkgdir}/usr/share/hunspell/vi_VN-new.aff"
}
